import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'meal_mate.settings')
django.setup()

from delivery.models import Restaurant, MenuItem

restaurants_data = [
    {
        "name": "Domino's Pizza",
        "picture": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=600",
        "cuisine": "Italian, Fast Food",
        "rating": 4.2,
        "price_for_two": 400
    },
    {
        "name": "KFC",
        "picture": "https://images.unsplash.com/photo-1513639776629-7b61b0ac49cb?w=600",
        "cuisine": "Fast Food, Chicken",
        "rating": 4.0,
        "price_for_two": 500
    },
    {
        "name": "Haldiram's",
        "picture": "https://images.unsplash.com/photo-1606491956689-2ea866880c84?w=600",
        "cuisine": "North Indian",
        "rating": 4.5,
        "price_for_two": 350
    },
    {
        "name": "Behrouz Biryani",
        "picture": "https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?w=600",
        "cuisine": "Biryani, Mughlai",
        "rating": 4.3,
        "price_for_two": 700
    },
    {
        "name": "Meghana Foods",
        "picture": "https://images.unsplash.com/photo-1589302168068-964664d93cb0?w=600",
        "cuisine": "Andhra, Biryani",
        "rating": 4.6,
        "price_for_two": 600
    }
]

menu_items_data = [
    # Domino's
    {"restaurant_name": "Domino's Pizza", "name": "Margherita", "picture": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=600", "description": "Classic delight with 100% real mozzarella cheese", "price": 199.0, "is_veg": True},
    {"restaurant_name": "Domino's Pizza", "name": "Pepperoni", "picture": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=600", "description": "Classic American taste with beef pepperoni", "price": 399.0, "is_veg": False},
    
    # KFC
    {"restaurant_name": "KFC", "name": "Zinger Burger", "picture": "https://images.unsplash.com/photo-1610440042657-612c34d95e9f?w=600", "description": "Signature chicken burger with mayo", "price": 189.0, "is_veg": False},
    {"restaurant_name": "KFC", "name": "Veg Zinger", "picture": "https://images.unsplash.com/photo-1550547660-d9450f859349?w=600", "description": "Crispy veg patty with special sauces", "price": 169.0, "is_veg": True},
    
    # Haldiram's
    {"restaurant_name": "Haldiram's", "name": "Chole Bhature", "picture": "https://images.unsplash.com/photo-1626132647523-66f5bf380027?w=600", "description": "Spicy chickpea curry with fried bread", "price": 150.0, "is_veg": True},
    {"restaurant_name": "Haldiram's", "name": "Masala Dosa", "picture": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600", "description": "Crispy crepe with potato filling", "price": 120.0, "is_veg": True},
    
    # Behrouz Biryani
    {"restaurant_name": "Behrouz Biryani", "name": "Chicken Biryani", "picture": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600", "description": "Dum cooked chicken biryani with spices", "price": 349.0, "is_veg": False},
    {"restaurant_name": "Behrouz Biryani", "name": "Paneer Biryani", "picture": "https://images.unsplash.com/photo-1633945274405-b6c8069047b0?w=600", "description": "Aromatic biryani with soft paneer cubes", "price": 299.0, "is_veg": True},
    
    # Meghana Foods
    {"restaurant_name": "Meghana Foods", "name": "Mutton Biryani", "picture": "https://images.unsplash.com/photo-1645177628172-a94c1f96e6db?w=600", "description": "Spicy Andhra style mutton biryani", "price": 390.0, "is_veg": False},
    {"restaurant_name": "Meghana Foods", "name": "Chicken 65", "picture": "https://images.unsplash.com/photo-1610057099443-fde8c4d50f91?w=600", "description": "Deep fried spicy chicken appetizer", "price": 250.0, "is_veg": False},
]

print("Seeding database with restaurants and menu items...")

for r_data in restaurants_data:
    rest, created = Restaurant.objects.get_or_create(
        name=r_data["name"],
        defaults={
            "picture": r_data["picture"],
            "cuisine": r_data["cuisine"],
            "rating": r_data["rating"],
            "price_for_two": r_data["price_for_two"]
        }
    )
    if created:
        print(f"Created restaurant: {rest.name}")
    else:
        print(f"Restaurant already exists: {rest.name}")

for m_data in menu_items_data:
    try:
        rest = Restaurant.objects.get(name=m_data["restaurant_name"])
        item, created = MenuItem.objects.get_or_create(
            restaurant=rest,
            name=m_data["name"],
            defaults={
                "picture": m_data["picture"],
                "description": m_data["description"],
                "price": m_data["price"],
                "is_veg": m_data["is_veg"]
            }
        )
        if created:
            print(f"Created menu item: {item.name} for {rest.name}")
        else:
            print(f"Menu item already exists: {item.name} for {rest.name}")
    except Restaurant.DoesNotExist:
        print(f"Could not find restaurant: {m_data['restaurant_name']}")

print("Seeding completed successfully!")
