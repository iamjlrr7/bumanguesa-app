from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from dining.models import Table
from menu.models import Category, MenuItem
from decimal import Decimal

class Command(BaseCommand):
    help = "Carga mesas, meseros y menú Bumanguesa"

    def handle(self, *args, **kwargs):
        # 1) Mesas (1..15)
        for n in range(1, 16):
            Table.objects.get_or_create(number=n)
        self.stdout.write(self.style.SUCCESS("✓ 15 mesas creadas/actualizadas"))

        # 2) Grupo MESERO + 4 usuarios
        waiters, _ = Group.objects.get_or_create(name="MESERO")
        base_users = [
            ("mesero1", "Mesero Uno"),
            ("mesero2", "Mesero Dos"),
            ("mesero3", "Mesero Tres"),
            ("mesero4", "Mesero Cuatro"),
        ]
        for username, first_name in base_users:
            u, created = User.objects.get_or_create(username=username, defaults={"first_name": first_name})
            if created:
                u.set_password("Mesero123*")
                u.is_staff = False
                u.save()
            u.groups.add(waiters)
        self.stdout.write(self.style.SUCCESS("✓ 4 meseros creados (clave: Mesero123*)"))

        # 3) Menú (categorías + ítems). Precios según tus PDFs
        menu_data = {
            "TÍPICO SANTANDEREANO": [
                ("Mute Santandereano", "Sopa típica santandereana.", "15000"),
                ("Cordero al barril", "Cordero asado al barril con pepitoria.", "30000"),
                ("Carne Oreada", "250g carne oreada asada.", "28000"),
            ],
            "CARNES": [
                ("Carne Asada", "250g res a la parrilla.", "28000"),
                ("Lomo de Cerdo", "250g lomo a la parrilla.", "28000"),
                ("Pechuga Asada", "250g pechuga a la parrilla.", "28000"),
            ],
            "PESCADOS (Trucha/Cazuela)": [
                ("Trucha", "A la parrilla con arroz y patacón.", "34000"),
                ("Trucha al ajillo", "Trucha con salsa de ajo.", "35000"),
                ("Trucha marinera", "Trucha con salsa frutos del mar.", "45000"),
                ("Cazuela de mariscos", "Caldo sustancioso de mariscos.", "35000"),
            ],
            "PESCADOS (Mojarra/Bagre)": [
                ("Mojarra Frita", "Con arroz, patacón y ensalada.", "28000"),
                ("Mojarra en Salsa", "Salsa criolla.", "30000"),
                ("Bagre frito", "Bagre frito con guarniciones.", "35000"),
                ("Bagre en Salsa", "Salsa criolla.", "37000"),
            ],
            "HAMBURGUESAS": [
                ("Hamburguesa Sencilla", "Pan brioche, carne de res, queso, cebolla caramelizada y vegetales.", "25000"),
                ("Chori Burguer", "Carne de res + chorizo ahumado y toppings.", "19000"),
                ("Hamburguesa Maicerita", "Carne + pechuga + maíz cremoso, etc.", "19000"),
                ("Hamburguesa Mágica", "Carne, queso fundido, maduro, queso crema, tocineta, etc.", "22000"),
                ("Hamburguesa Bumanguesa", "Carne + pechuga desmechada + arepa de maíz pelao, etc.", "15000"),
                ("SuperBumanguesa (Doble)", "Doble carne + pechuga, piña asada, etc.", "29000"),
            ],
            "PERROS CALIENTES": [
                ("Perro Sencillo", "Salchicha, cebolla caramelizada, papa ripio y queso fundido.", "14000"),
                ("Perro Bumangués", "Americana + pollo + carne, tártara, tocineta, queso.", "18000"),
                ("Perro Garrotero", "Mix cárnico y queso fundido.", "20000"),
                ("Perro Callejero", "Salchicha + pollo, cebolla caramelizada, papa ripio, queso.", "15000"),
                ("Choriperro", "Chorizo Santarrosano, papa ripio, doble queso.", "12000"),
            ],
            "PAPAS LOCAS": [
                ("Arrecha (Personal)", "Papa francesa, pollo, carne, maíz, maduro, etc.", "16000"),
                ("Arrecha (2 personas)", "Porción para 2.", "29000"),
                ("Pinga (Personal)", "Carnes desmechadas y queso fundido.", "17000"),
                ("Pinga (2 personas)", "Porción para 2.", "31000"),
                ("Chucureña (2 personas)", "Variante especial.", "33000"),
            ],
            "PICADAS": [
                ("De mi tierra (Personal)", "Mixta con carnes y arepa de maíz pelao.", "18000"),
                ("De mi tierra (5 personas)", "Bandeja grande.", "85000"),
                ("Mixta (Personal)", "Con costillas BBQ y más.", "18000"),
                ("Mixta (5 personas)", "Bandeja grande.", "85000"),
            ],
            "ESPECIALES": [
                ("Carne Oreada", "250g oreada con arepas y papa criolla.", "28000"),
                ("Costillitas de cerdo BBQ", "250g costillas BBQ con papas.", "25000"),
                ("Montaditos", "3 patacones con carne/pollo/mixto y queso.", "23000"),
                ("Desgranado suculento", "Maicitos, pollo, tocineta, queso.", "21000"),
            ],
            "BEBIDAS": [
                ("Gaseosa Personal", "", "3500"),
                ("Gaseosa 1.5L", "", "8000"),
                ("Gaseosa Mega", "", "14000"),
                ("Botella de agua", "", "2500"),
                ("Jugo Fresa (agua/leche)", "", "6000"),
                ("Jugo Mora (agua/leche)", "", "6000"),
                ("Jugo Maracuyá (agua/leche)", "", "6000"),
                ("Jugo Mango (agua/leche)", "", "6000"),
                ("Jugo en Jarra (agua/leche)", "", "22000"),
                ("Limonada Campesina (pers/jarra)", "", "3500"),
                ("Limonada Natural (pers/jarra)", "", "3500"),
                ("Limonada Mango Biche", "", "7000"),
                ("Limonada Hierbabuena", "", "5000"),
                ("Limonada de Piña", "", "6000"),
                ("Limonada de Coco", "", "9000"),
                ("Cerezada", "", "9000"),
                ("Soda", "", "3500"),
                ("Soda Frutos Amarillos", "", "7000"),
                ("Soda Frutos Rojos", "", "7000"),
                ("Soda de Maracuyá", "", "7000"),
                ("Cerveza Club Colombia", "", "5000"),
                ("Cerveza Águila", "", "4000"),
                ("Cerveza Águila light", "", "4500"),
                ("Cerveza Poker", "", "4000"),
                ("Michelada tradicional", "", "2000"),
                ("Michelada de mango", "", "3000"),
                ("Michelada de cereza", "", "4000"),
            ],
            "ADICIONALES": [
                ("Arepa de maíz pelao", "", "4000"),
                ("Papas a la francesa", "", "5000"),
                ("Papa criolla", "", "5000"),
                ("Tocineta", "", "2000"),
                ("Pollo desmechado", "", "5000"),
                ("Carne desmechada", "", "5000"),
                ("Carne de hamburguesa", "", "8000"),
                ("Huevo frito", "", "2000"),
                ("Piña asada", "", "2500"),
                ("Aros de cebolla", "", "2000"),
            ],
        }

        # Insertar categorías/ítems
        total_items = 0
        for cat_name, items in menu_data.items():
            cat, _ = Category.objects.get_or_create(name=cat_name)
            for name, desc, price in items:
                MenuItem.objects.update_or_create(
                    category=cat, name=name,
                    defaults={"description": desc, "price": Decimal(price), "is_active": True}
                )
                total_items += 1

        self.stdout.write(self.style.SUCCESS(f"✓ Menú cargado/actualizado ({total_items} ítems)"))
        self.stdout.write(self.style.SUCCESS("✅ Semilla completa."))
