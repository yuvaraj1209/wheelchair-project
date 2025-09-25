import asyncio
import websockets
import json
import logging
from motor_control import forward, backward, left, right, stop

# ================= CONFIG =================
SERVER_URI = "ws://192.168.137.143:5000"  # replace with your server IP
LOG_TO_CONSOLE = True

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("BotClient")

# ================= Bot Client =================
class BotClient:
    def __init__(self, uri):
        self.uri = uri
        self.websocket = None

    async def connect(self):
        try:
            self.websocket = await websockets.connect(self.uri)
            log.info(f"✅ Connected to server at {self.uri}")
            await self.listen()
        except Exception as e:
            log.error(f"❌ Connection failed: {e}")

    async def listen(self):
        try:
            async for message in self.websocket:
                try:
                    data = json.loads(message)
                    if data.get("event") == "HEAD_MOVE":
                        direction = data["payload"]["direction"]
                        self.move_bot(direction)
                except Exception as e:
                    log.error(f"❌ Invalid message: {e}")
        except websockets.ConnectionClosed:
            log.warning("🔌 Connection closed by server")
            stop()
        except Exception as e:
            log.error(f"❌ Error: {e}")
            stop()

    def move_bot(self, direction):
        if direction == "forward":
            forward()
        elif direction == "backward":
            backward()
        elif direction == "left":
            left()
        elif direction == "right":
            right()
        elif direction == "stop":
            stop()
        else:
            stop()

        if LOG_TO_CONSOLE:
            log.info(f"[BOT] Move: {direction}")

# ================= Main =================
async def main():
    client = BotClient(SERVER_URI)
    await client.connect()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        stop()
        log.info("🛑 Bot client stopped by user")
