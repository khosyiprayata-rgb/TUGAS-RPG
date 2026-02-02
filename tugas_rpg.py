"""
Latihan Pertemuan 2 - Python OOP
RPG Party vs Boss
Nama: [Isi dengan nama Anda]
Kelas: X
"""

class Hero:
    def __init__(self, name, job, hp, hero_type="hero"):
        """
        Inisialisasi karakter Hero
        
        Parameters:
        - name: nama karakter
        - job: peran/role karakter (Warrior, Mage, Healer, Monster, Boss)
        - hp: health points
        - hero_type: tipe karakter (hero/normal/boss)
        """
        self.name = name
        self.job = job
        self.hp = hp
        self.max_hp = hp  # Simpan HP maksimal untuk Rage Mode
        self.type = hero_type
        self.is_rage = False  # Status Rage Mode untuk boss
        
        print(f"✨ {self.name} memasuki arena!")
    
    def is_alive(self):
        """Mengecek apakah karakter masih hidup"""
        return self.hp > 0
    
    def attack(self, enemy, damage):
        """
        Menyerang musuh
        
        Parameters:
        - enemy: target yang diserang
        - damage: jumlah damage yang diberikan
        """
        # Cek apakah penyerang masih hidup
        if not self.is_alive():
            print(f"❌ {self.name} sudah mati dan tidak bisa menyerang!")
            return
        
        # Cek apakah damage valid (tidak 0 atau negatif)
        if damage <= 0:
            print(f"❌ Damage harus lebih dari 0!")
            return
        
        # Cek apakah musuh masih hidup
        if not enemy.is_alive():
            print(f"❌ {enemy.name} sudah mati!")
            return
        
        # Cek apakah boss dalam Rage Mode
        if self.type == "boss" and self.hp <= self.max_hp / 2 and not self.is_rage:
            self.is_rage = True
            print(f"😈 {self.name} memasuki RAGE MODE!")
        
        # Hitung damage akhir
        final_damage = damage
        is_critical = False
        
        # Boss dalam Rage Mode memberikan Critical Hit
        if self.type == "boss" and self.is_rage:
            final_damage = damage * 2
            is_critical = True
        
        # Tampilkan pesan serangan
        if is_critical:
            print(f"⚔️ CRITICAL HIT! {self.name} menyerang {enemy.name} dengan damage {final_damage}!")
        else:
            print(f"⚔️ {self.name} menyerang {enemy.name} dengan damage {final_damage}!")
        
        # Musuh menerima damage
        enemy.take_damage(final_damage)
    
    def take_damage(self, damage):
        """
        Menerima damage dari musuh
        
        Parameters:
        - damage: jumlah damage yang diterima
        """
        # Kurangi HP
        self.hp -= damage
        
        # HP tidak boleh kurang dari 0
        if self.hp < 0:
            self.hp = 0
        
        print(f"💔 {self.name} menerima {damage} damage! HP tersisa: {self.hp}/{self.max_hp}")
        
        # Tampilkan pesan jika mati
        if self.hp == 0:
            print(f"💀 {self.name} telah tumbang!")
    
    def heal(self, heal_amount=None):
        """
        Heal diri sendiri atau karakter lain
        Heal amount disesuaikan dengan role
        """
        # Cek apakah karakter masih hidup
        if not self.is_alive():
            print(f"❌ {self.name} sudah mati dan tidak bisa heal!")
            return
        
        # Tentukan heal amount berdasarkan role jika tidak ditentukan
        if heal_amount is None:
            if self.job == "Healer":
                heal_amount = 40  # Healer heal lebih besar
            elif self.job == "Warrior":
                heal_amount = 20
            elif self.job == "Mage":
                heal_amount = 15
            else:
                heal_amount = 10
        
        # Heal HP
        old_hp = self.hp
        self.hp += heal_amount
        
        # HP tidak boleh lebih dari max HP
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        
        actual_heal = self.hp - old_hp
        print(f"💚 {self.name} melakukan heal sebesar {actual_heal}! HP sekarang: {self.hp}/{self.max_hp}")


# ============================================
# SIMULASI CERITA RPG
# ============================================

print("=" * 60)
print("🎮 SELAMAT DATANG DI RPG ADVENTURE!")
print("=" * 60)
print()

# TUGAS 1 - PARTY HERO (3 hero dengan role berbeda)
print("📌 PEMBENTUKAN PARTY HERO")
print("-" * 60)
warrior = Hero("Zilong", "Warrior", 120, "hero")
mage = Hero("Eudora", "Mage", 80, "hero")
healer = Hero("Rafaela", "Healer", 90, "hero")
print()

# TUGAS 2 - MUSUH (normal & boss)
print("📌 KEMUNCULAN MUSUH")
print("-" * 60)
goblin = Hero("Goblin", "Monster", 60, "normal")
boss = Hero("Raja Iblis", "Boss", 200, "boss")
print()

# ============================================
# CHAPTER 1: PARTY VS GOBLIN
# ============================================
print("=" * 60)
print("⚔️ CHAPTER 1: PERTARUNGAN MELAWAN GOBLIN")
print("=" * 60)
print()

# Warrior menyerang Goblin
warrior.attack(goblin, 25)
print()

# Goblin menyerang balik Warrior
goblin.attack(warrior, 15)
print()

# Mage menyerang Goblin
mage.attack(goblin, 30)
print()

# Goblin menyerang Mage
goblin.attack(mage, 20)
print()

# Warrior memberikan serangan akhir
warrior.attack(goblin, 20)
print()

# Goblin mencoba menyerang tapi sudah mati (TUGAS 3 - aturan mati)
goblin.attack(warrior, 10)
print()

print("✅ Goblin telah dikalahkan!")
print()

# ============================================
# CHAPTER 2: PARTY VS RAJA IBLIS (BOSS)
# ============================================
print("=" * 60)
print("👹 CHAPTER 2: PERTARUNGAN MELAWAN RAJA IBLIS")
print("=" * 60)
print()

# Healer heal party sebelum battle
print("📌 Persiapan Battle")
print("-" * 60)
healer.heal()
warrior.heal()
mage.heal()
print()

print("📌 Battle Dimulai!")
print("-" * 60)

# Warrior menyerang Boss
warrior.attack(boss, 35)
print()

# Boss menyerang balik Warrior
boss.attack(warrior, 25)
print()

# Mage menyerang Boss (damage besar karena Mage)
mage.attack(boss, 40)
print()

# Boss menyerang Mage
boss.attack(mage, 30)
print()

# Warrior menyerang lagi
warrior.attack(boss, 35)
print()

# TUGAS 5 - Boss masuk RAGE MODE (HP <= 50%)
# Boss sekarang akan menyerang dengan Critical Hit
boss.attack(warrior, 30)  # Ini akan menjadi Critical Hit!
print()

# Healer mencoba heal Warrior
healer.heal()
print()

# Mage memberikan serangan besar
mage.attack(boss, 45)
print()

# Boss critical hit lagi
boss.attack(mage, 35)  # Critical Hit karena masih Rage Mode
print()

# Mage tumbang, coba heal tapi gagal (TUGAS 3)
mage.heal()
print()

# Warrior dan Healer serang bergantian
warrior.attack(boss, 40)
print()

healer.attack(boss, 20)
print()

# Boss menyerang Healer
boss.attack(healer, 30)
print()

# Warrior memberikan serangan akhir
warrior.attack(boss, 45)
print()

# Boss mencoba menyerang tapi sudah mati
boss.attack(warrior, 30)
print()

print("=" * 60)
print("🎉 SELAMAT! PARTY BERHASIL MENGALAHKAN RAJA IBLIS!")
print("=" * 60)
print()

# Status akhir party
print("📊 STATUS AKHIR PARTY:")
print("-" * 60)
print(f"⚔️ {warrior.name} (Warrior) - HP: {warrior.hp}/{warrior.max_hp} - {'✅ Hidup' if warrior.is_alive() else '💀 Mati'}")
print(f"🔮 {mage.name} (Mage) - HP: {mage.hp}/{mage.max_hp} - {'✅ Hidup' if mage.is_alive() else '💀 Mati'}")
print(f"💚 {healer.name} (Healer) - HP: {healer.hp}/{healer.max_hp} - {'✅ Hidup' if healer.is_alive() else '💀 Mati'}")
print()
print("👑 TAMAT")