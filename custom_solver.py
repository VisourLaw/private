from util import Util
import random
from curl_cffi import requests
import time
from uuid import uuid4
from datetime import datetime

# --- CDS-Solver Configuration ---
config = Util.get_config()

SOLVER_KEY = config["solverKey"]
SITE_KEY = "A2A14B1D-1AF3-C791-9BBC-EE33CC7A0A6F"  # Arkose Labs site key (Roblox)
CDS_CREATE_URL = "https://cds-solver.com/createTask"
CDS_GET_URL = "https://cds-solver.com/getTask"
# -------------------------------


def generate_realtime_cookies():
    """สร้างคุกกี้ Roblox แบบ realistic ตามเวลาจริง"""
    now = datetime.now()
    current_date = now.strftime("%m/%d/%Y %H:%M:%S")

    cookies = {
        "rbx-ip2": "1",
        "RBXEventTrackerV2": f"CreateDate={current_date}&rbxid=&browserid={int(now.timestamp() * 1000)}",
        "GuestData": f"UserID=-{random.randint(100000000, 999999999)}",
        "RBXPaymentsFlowContext": f"{uuid4()},",
        "RBXcb": "RBXViralAcquisition%3Dfalse%26RBXSource%3Dfalse%26GoogleAnalytics%3Dfalse"
    }
    return "; ".join([f"{k}={v}" for k, v in cookies.items()])


def get_token(roblox_session: requests.Session, blob, proxy, cookies: str = None):
    """
    แก้ FunCaptcha (Arkose Labs) ด้วย CDS Solver
    - รองรับ auto retry กรณี error: pow
    - เพิ่ม random browser fingerprint
    """

    if not cookies:
        cookies = generate_realtime_cookies()

    for retry in range(3):  # 🔁 ลองใหม่ได้สูงสุด 3 ครั้ง
        try:
            payload = {
                "api_key": SOLVER_KEY,
                "site_key": SITE_KEY,
                "browser_version": random.choice([138, 139, 140, 141]),
                "locale": "en-US",
                "proxy": proxy,
                "blob": blob,
                "cookies": cookies
            }

            resp = requests.post(CDS_CREATE_URL, json=payload, timeout=60).json()

            # ตรวจสอบสถานะสร้าง Task
            if resp.get("status") != "started":
                err = resp.get("error", "Unknown error")
                if err == "pow":
                    print("⚠️ CDS แจ้ง error: POW → หน่วงเวลา 2 วินาทีแล้วลองใหม่...")
                    time.sleep(2)
                    continue
                print(f"❌ ไม่สามารถสร้าง task ได้: {err}")
                return None

            task_id = resp.get("task_id")
            print(f"✅ Task ถูกสร้างแล้ว: {task_id}")

            # ⏳ Poll รอผล
            for _ in range(80):  # ~120s (1.5s × 80)
                poll_payload = {
                    "api_key": SOLVER_KEY,
                    "task_id": task_id
                }
                solution = requests.post(CDS_GET_URL, json=poll_payload, timeout=10).json()

                status = solution.get("status")

                if status == "processing":
                    time.sleep(1.5)
                    continue
                elif status == "success":
                    print("🎉 แก้ Captcha สำเร็จแล้ว!")
                    return solution.get("token")
                elif status == "failed":
                    err = solution.get("error", "Unknown error")
                    if err == "pow":
                        print("⚠️ ได้รับ error POW ระหว่าง solve → รอแล้วลองใหม่...")
                        time.sleep(2)
                        break  # ออกจาก loop เพื่อ retry ใหม่
                    print(f"❌ Solver ล้มเหลว: {err}")
                    return None
            else:
                print("⌛ หมดเวลา (120 วินาที) รอผลลัพธ์ Captcha")

        except Exception as e:
            print(f"⚠️ Error ระหว่าง solve: {e}")
            time.sleep(1)

    print("🚫 ล้มเหลวหลังจากลองทั้งหมด 3 ครั้ง")
    return None
