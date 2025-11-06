from random import choice, randint, random
import string

class RobloxProfile:
    @staticmethod
    def get_username():
        word_parts = [
            # ใช้ list เดิม
            "Shadow", "Flame", "Wolf", "Tiger", "Dragon", "Phoenix", "Hunter", "Star", "Ghost",
            "Legend", "Galaxy", "Frost", "Sonic", "Crystal", "Silver", "Dark", "Power", "Magic", "Light",
            "Alpha", "King", "Queen", "Master", "Pro", "Hero", "Knight", "Beast", "Epic", "Ultra",
            "Fire", "Storm", "Blaze", "Ice", "Sky", "Thunder", "Raven", "Fox", "Lion", "Eagle",
            "Night", "Dawn", "Viper", "Blade", "Hawk", "Claw", "Venom", "Echo", "Bane", "Mystic",
            "Cyber", "Nova", "Orbit", "Pixel", "Glitch", "Byte", "Circuit", "Spark", "Neon", "Chase",
            "Rogue", "Stealth", "Fusion", "Prism", "Wraith", "Saber", "Pulse", "Zero", "Fury",
            "Builder", "Ninja", "Gamer", "Lava", "Stream", "Craft", "Miner", "Block", "Code", "Playz",
            "Panda", "Bear", "Slime", "Duck", "Bacon", "Cookie", "Rocket", "Moon", "Starry", "Turbo",
            "Lucky", "Flash", "Arrow", "Ace", "Omega", "Chaos", "Pixelated", "Void", "Rift", "Toxic",
            "Golden", "Blizzard", "Inferno", "Vortex", "Zoom", "Aqua", "Primal", "Chill", "Hyper", "Stormy",
            "Zap", "Flick", "Max", "Jelly", "Turbo", "Rift", "Blast", "Skater", "Dancer", "Builder",
            "Drift", "Hero", "Haze", "Craze", "Giga", "Sparkly", "Pixel", "Echo", "Rider"
        ]

        human_names = [
            # ใช้ list เดิม
            "Liam", "Emma", "Noah", "Olivia", "Oliver", "Ava", "Elijah", "Sophia", "Lucas", "Isabella",
            "Mason", "Mia", "Ethan", "Charlotte", "Logan", "Amelia", "Aiden", "Harper", "James", "Evelyn",
            "Jayden", "Abigail", "Henry", "Ella", "Sebastian", "Aria", "Jackson", "Scarlett", "Alexander", "Grace",
            "Mateo", "Chloe", "Michael", "Victoria", "Daniel", "Zoe", "William", "Luna", "Levi", "Hannah",
            "Gabriel", "Addison", "Carter", "Willow", "Wyatt", "Nora", "Isaac", "Layla", "Eli", "Hazel",
            "Samuel", "Ellie", "Jack", "Paisley", "Owen", "Aurora", "Luke", "Brooklyn", "Julian", "Savannah",
            "Jaxon", "Grayson", "Hunter", "Zayden", "Ezra", "Kaylee", "Aubrey", "Riley", "Brooklynn", "Asher"
        ]

        # 1. บังคับให้ไม่มีตัวคั่น
        separators = [""] 
        # 2. ให้มีโอกาสใช้ชื่อคนน้อยลง เพื่อเน้นคำศัพท์เกม
        part1 = choice(human_names) if random() < 0.2 else choice(word_parts) 
        part2 = choice(word_parts)

        while part2.lower() == part1.lower():
            part2 = choice(word_parts)

        # 3. สร้างตัวเลข 3-4 หลักมาใช้เสมอ
        random_digits = str(randint(1000, 9999)) if random() < 0.8 else str(randint(100, 999))
        
        # 4. ไม่มีการใช้ part3 (เพื่อให้ชื่อสั้นลงตามตัวอย่าง)
        parts = [part1, part2]

        # สร้างชื่อผู้ใช้โดยไม่มีตัวคั่น
        username = "".join("".join(parts).split())

        # ปิดการใช้งาน Xx_..._xX, birth_year, short_number, _YT, random upper
        # เพื่อให้ได้รูปแบบที่แน่นอนตามที่คุณต้องการ
        
        # 5. การแทนที่ o เป็น 0 หรือ e เป็น 3 ยังคงอยู่
        username = username.replace("o", "0") if random() < 0.2 else username
        username = username.replace("e", "3") if random() < 0.2 else username

        # 6. ตัดส่วนชื่อเพื่อให้พอดีกับการเพิ่มตัวเลข
        username = username[:15]

        # 7. เพิ่มตัวเลข 3-4 หลักที่บังคับไว้
        username += random_digits

        # 8. การตัดความยาวสุดท้าย
        if len(username) < 3:
            username += str(randint(10, 99))
        if len(username) > 20:
            username = username[:20]

        return username
    
    @staticmethod
    def get_password() -> str:
        # ใช้รหัสผ่านที่ซับซ้อนตามที่ได้แก้ไขไปแล้ว
        characters = string.ascii_letters + string.digits
        length = randint(12, 15)
        password = ''.join(choice(characters) for i in range(length))
        return password
    
    @staticmethod
    def get_birth_day() -> str:
        days = [str(i).zfill(2) for i in range(1, 29)]
        months = [str(i).zfill(2) for i in range(1, 13)]
        years = [str(x) for x in range(1997, 2007)]
        return f"{choice(years)}-{choice(months)}-{choice(days)}T23:00:00.000Z"
    
    @staticmethod
    def get_gender() -> int:
        return randint(1, 2)