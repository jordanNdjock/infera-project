import asyncio
from tortoise import Tortoise
from app.core.database import TORTOISE_ORM
from app.models.user import User
from app.core.security import hash_password

async def run_seeds():
    print("Initialisation de Tortoise...")
    await Tortoise.init(config=TORTOISE_ORM)
    
    print("Génération des données (seeding)...")
    
    # Exemples de données
    users_to_create = [
        {
            "username": "admin",
            "email": "admin@infera.com",
            "password": hash_password("admin123"),
            "is_admin": True
        },
        {
            "username": "jordan",
            "email": "jordan@infera.com",
            "password": hash_password("jordan123"),
            "is_admin": False
        }
    ]
    
    for user_data in users_to_create:
        user, created = await User.get_or_create(
            email=user_data["email"],
            defaults=user_data
        )
        if created:
            print(f"Utilisateur créé : {user.email}")
        else:
            print(f"Utilisateur déjà existant : {user.email}")

    print("Seeding terminé avec succès !")
    await Tortoise.close_connections()

if __name__ == "__main__":
    asyncio.run(run_seeds())
