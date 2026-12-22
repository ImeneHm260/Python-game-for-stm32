import queue
import threading
import time


ALLOWED_COMMANDS = frozenset(
    {"PING", "CAL", "LED3=1", "LED4=1", "LED5=1", "LED6=1"}
)


def parse_telemetry(line: str) -> int | None:
    """Return roll in tenths of a degree from T:roll,pitch,button."""
    try:
        message_type, values = line.strip().split(":", 1)
        if message_type != "T":
            return None
        roll, _pitch, _button = values.split(",")
        return int(roll)
    except (ValueError, TypeError):
        return None


def roll_to_axis(roll: int | None, dead_zone: int, max_angle: int, sensitivity: float) -> float:
    if roll is None or abs(roll) <= dead_zone:
        return 0.0
    usable_range = max(1, max_angle - dead_zone)
    amount = min(1.0, (abs(roll) - dead_zone) / usable_range) * sensitivity
    return max(-1.0, min(1.0, amount if roll > 0 else -amount))


class SerialManager:
    """Non-blocking serial reader; only the worker thread touches the port."""

    def __init__(self, port: str, baud_rate: int = 9600) -> None:
        self.port = port
        self.baud_rate = baud_rate
        self._stop = threading.Event()
        self._commands: queue.Queue[str] = queue.Queue()
        self._lock = threading.Lock()
        self._roll: int | None = None
        self._status = "CONNECTING"
        self._thread = threading.Thread(target=self._run, name="stm32-serial", daemon=True)

    def start(self) -> None:
        self._thread.start()

    def close(self) -> None:
        self._stop.set()
        self._thread.join(timeout=1.0)

    def get_roll(self) -> int | None:
        with self._lock:
            return self._roll

    @property
    def status(self) -> str:
        with self._lock:
            return self._status

    def send(self, command: str) -> bool:
        if command not in ALLOWED_COMMANDS:
            return False
        self._commands.put(command)
        return True

    def _set_status(self, status: str) -> None:
        with self._lock:
            self._status = status

    def _run(self) -> None:
        try:
            import serial
        except ImportError:
            self._set_status("PYSERIAL MISSING")
            return

        while not self._stop.is_set():
            connection = None
            try:
                self._set_status("CONNECTING")
                connection = serial.Serial(
                    self.port,
                    self.baud_rate,
                    bytesize=serial.EIGHTBITS,
                    parity=serial.PARITY_NONE,
                    stopbits=serial.STOPBITS_ONE,
                    timeout=0.1,
                    write_timeout=0.2,
                )
                self._set_status("CONNECTED")
                while not self._stop.is_set():
                    raw = connection.readline()
                    if raw:
                        roll = parse_telemetry(raw.decode("ascii", errors="ignore"))
                        if roll is not None:
                            with self._lock:
                                self._roll = roll

                    self._send_pending(connection)
            except (serial.SerialException, OSError) as error:
                self._set_status(f"RETRY: {error.__class__.__name__}")
                self._stop.wait(1.0)
            finally:
                if connection is not None:
                    try:
                        connection.close()
                    except (serial.SerialException, OSError):
                        self._set_status("DISCONNECTED")

    def _send_pending(self, connection) -> None:
        while True:
            try:
                command = self._commands.get_nowait()
            except queue.Empty:
                return
            connection.write((command + "\n").encode("ascii"))
