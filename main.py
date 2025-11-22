from abc import ABC, abstractmethod

# ============================================================
# S — SINGLE RESPONSIBILITY PRINCIPLE (SRP)
# Cada clase debe tener una sola responsabilidad.
# Las clases de espadas solo calculan daño.
# Las clases de guerreros solo realizan ataques.
# Las "Factory" solo crean objetos.
# ============================================================

# ============================================================
# I — INTERFACE SEGREGATION PRINCIPLE (ISP)
# Las interfaces deben ser pequeñas y enfocadas.
# La clase Sword solo obliga a implementar damage(),
# nada más. No se obliga a métodos innecesarios.
# ============================================================

class Sword(ABC):
    """Interfaz base de las espadas.
    - ISP: solo define el comportamiento esencial (damage).
    - DIP: los guerreros dependen de esta interfaz, no de clases concretas.
    """

    @abstractmethod
    def damage(self) -> int:
        pass


# Implementaciones concretas de Sword
class FireSword(Sword):
    def damage(self) -> int:
        return 30


class IceSword(Sword):
    def damage(self) -> int:
        return 20


class ThunderSword(Sword):
    def damage(self) -> int:
        return 25


# ============================================================
# O — OPEN/CLOSED PRINCIPLE (OCP)
# Las clases están abiertas a extensión (puedes crear más guerreros
# o espadas) pero cerradas a modificación.
# No debes modificar Warrior para agregar un nuevo tipo de guerrero.
# Solo creas una nueva clase que herede.
# ============================================================

class Warrior(ABC):
    """Clase base de un guerrero.
    - OCP: permite crear nuevos guerreros sin alterar este código.
    - DIP: depende de la abstracción Sword, no de una espada concreta.
    """

    def __init__(self, sword: Sword):
        # ============================================================
        # D — DEPENDENCY INVERSION PRINCIPLE (DIP)
        # Inyección de dependencias:
        # Se pasa una espada desde fuera, no se instancia aquí.
        # Warrior no depende de FireSword / IceSword / ThunderSword,
        # sino de la INTERFAZ Sword.
        #
        # Esto evita acoplamiento y permite cambiar la espada
        # sin modificar la clase del guerrero.
        # ============================================================
        self.sword = sword

    @abstractmethod
    def attack(self):
        pass


class Samurai(Warrior):
    def attack(self):
        print(f"Samurai ataca con {self.sword.__class__.__name__} causando {self.sword.damage()} de daño.")


class Knight(Warrior):
    def attack(self):
        print(f"Caballero ataca con {self.sword.__class__.__name__} causando {self.sword.damage()} de daño.")


class Viking(Warrior):
    def attack(self):
        print(f"Vikingo ataca con {self.sword.__class__.__name__} causando {self.sword.damage()} de daño.")


# ============================================================
# L — LISKOV SUBSTITUTION PRINCIPLE (LSP)
# Cualquier subclase debe poder sustituir a su clase base sin romper nada.
#
# Ejemplos:
# - Cualquier Sword (FireSword, IceSword, etc.) puede usarse como Sword
# - Cualquier Warrior (Samurai, Knight, Viking) puede usarse como Warrior
#
# El juego funciona igual sin importar qué implementación se use.
# ============================================================


# ============================================================
# FACTORIES: Aportan SRP + OCP al centralizar la creación de objetos.
# ============================================================

class WarriorFactory:
    @staticmethod
    def create_warrior(warrior_type: str, sword: Sword) -> Warrior:
        # SRP: solo crea guerreros
        # OCP: agregar un guerrero nuevo no requiere cambiar esta clase
        warriors = {
            "samurai": Samurai,
            "knight": Knight,
            "viking": Viking,
        }
        return warriors[warrior_type.lower()](sword)


class SwordFactory:
    @staticmethod
    def create_sword(sword_type: str) -> Sword:
        # SRP: solo crea espadas
        # OCP: se pueden agregar nuevas espadas sin modificar lógica
        swords = {
            "fire": FireSword,
            "ice": IceSword,
            "thunder": ThunderSword,
        }
        return swords[sword_type.lower()]()


# ============================================================
# EJECUCIÓN DEL JUEGO
# ============================================================

def main():
    print("=== Selecciona un guerrero ===")
    print("1. Samurai\n2. Caballero\n3. Vikingo")
    warrior_choice = input("Opción: ")

    print("\n=== Selecciona una espada ===")
    print("1. Fire Sword\n2. Ice Sword\n3. Thunder Sword")
    sword_choice = input("Opción: ")

    warrior_map = {"1": "samurai", "2": "knight", "3": "viking"}
    sword_map = {"1": "fire", "2": "ice", "3": "thunder"}

    # ============================================================
    # Inyección de dependencias
    #
    # 1) Primero creamos la espada en SwordFactory
    # 2) Luego la INYECTAMOS al crear el guerrero
    #
    # El guerrero NO crea la espada. Esto es DIP + SRP.
    # ============================================================
    sword = SwordFactory.create_sword(sword_map[sword_choice])
    warrior = WarriorFactory.create_warrior(warrior_map[warrior_choice], sword)

    print("\n=== COMBATE ===")
    warrior.attack()


if __name__ == "__main__":
    main()
