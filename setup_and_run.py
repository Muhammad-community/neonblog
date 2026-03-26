#!/usr/bin/env python3
"""
NeonBlog - Avtomatik o'rnatish va ishga tushirish skripti
"""
import os
import sys
import subprocess

def run(cmd, check=True):
    print(f"\n>>> {cmd}")
    result = subprocess.run(cmd, shell=True, check=check)
    return result

def main():
    print("""
╔══════════════════════════════════════════╗
║     ◈  NEONBLOG - SETUP WIZARD  ◈       ║
╚══════════════════════════════════════════╝
""")

    # Install dependencies
    print("📦 Kutubxonalar o'rnatilmoqda...")
    run(f"{sys.executable} -m pip install -r requirements.txt")

    # Migrations
    print("\n🗄️  Ma'lumotlar bazasi tayyorlanmoqda...")
    run(f"{sys.executable} manage.py makemigrations")
    run(f"{sys.executable} manage.py migrate")

    # Collect static
    run(f"{sys.executable} manage.py collectstatic --noinput", check=False)

    # Create superuser
    print("\n👤 Superuser yaratish...")
    print("   (Username: admin, Email: admin@neonblog.uz, Password: admin123)")
    create_admin = f"""
import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'neonblog.settings')
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@neonblog.uz', 'admin123')
    print('   ✅ Superuser yaratildi: admin / admin123')
else:
    print('   ℹ️  admin foydalanuvchisi allaqachon mavjud')
"""
    run(f'{sys.executable} -c "{create_admin}"', check=False)

    # Sample data
    print("\n📝 Namuna ma'lumotlar qo'shilmoqda...")
    sample = """
import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'neonblog.settings')
django.setup()
from django.contrib.auth import get_user_model
from blog.models import Category, Post
User = get_user_model()
admin = User.objects.get(username='admin')

cats_data = [
    ('Texnologiya', 'texnologiya', '#00ffff'),
    ('Dasturlash', 'dasturlash', '#ff006e'),
    ('Dizayn', 'dizayn', '#39ff14'),
    ('Ilm-Fan', 'ilm-fan', '#bf00ff'),
]
cats = {}
for name, slug, color in cats_data:
    c, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'color': color})
    cats[slug] = c

posts_data = [
    ('Django bilan zamonaviy web-ilovalar yaratish', 'dasturlash',
     'Django - bu Python dasturlash tilida yozilgan kuchli va tez veb-freymvork. U MVC arxitekturasiga asoslangan bo\'lib, tez prototiplash va ishlab chiqishga imkon beradi.\\n\\nDjango ning asosiy afzalliklari:\\n- ORM (Object Relational Mapper)\\n- Admin panel\\n- Xavfsizlik tizimi\\n- Template engine\\n- URL routing\\n\\nBu maqolada biz Django yordamida zamonaviy blog saytini qanday qilish haqida gaplashamiz.'),
    ('CSS Neon Animatsiyalar bilan Cyberpunk UI dizayn', 'dizayn',
     'Neon animatsiyalar zamonaviy veb-dizaynda juda mashhur bo\'lib bormoqda. CSS box-shadow va text-shadow xususiyatlari yordamida hayratlanarli neon effektlar yaratish mumkin.\\n\\nAsosiy texnikalar:\\n1. Neon glow effekti\\n2. Pulsatsiya animatsiyasi\\n3. Scanline effekti\\n4. Grid background\\n\\n:root {\\n  --neon-cyan: #00ffff;\\n  --glow: 0 0 20px var(--neon-cyan);\\n}'),
    ('Python da Machine Learning asoslari', 'texnologiya',
     'Machine Learning zamonaviy texnologiyaning eng muhim sohalaridan biridir. Python esa ML uchun eng keng tarqalgan tildir.\\n\\nPython ML kutubxonalari:\\n- NumPy - matematik hisob-kitoblar\\n- Pandas - ma\'lumotlar tahlili\\n- Scikit-learn - ML algoritmlari\\n- TensorFlow - chuqur o\'rganish\\n- PyTorch - neyron tarmoqlar'),
    ('Kvant fizika va kelajak texnologiyalar', 'ilm-fan',
     'Kvant fizika - bu eng kichik zarralar - atomlar va elementar zarralarning xatti-harakatini o\'rganadigan fizika bo\'limidir.\\n\\nKvant texnologiyaning asosiy sohalari:\\n- Kvant kompyuterlar\\n- Kvant kriptografiya\\n- Kvant sensorlar\\n\\nIBM va Google kabi kompaniyalar allaqachon kvant kompyuterlarini yaratmoqda.'),
]

for title, cat_slug, content in posts_data:
    if not Post.objects.filter(title=title).exists():
        Post.objects.create(
            title=title,
            content=content,
            author=admin,
            category=cats.get(cat_slug),
            status='published'
        )
print('   ✅ Namuna ma\\'lumotlar qo\\'shildi!')
"""
    run(f'{sys.executable} -c "{sample}"', check=False)

    print("""
╔══════════════════════════════════════════╗
║        ✅  TAYYOR!                       ║
╠══════════════════════════════════════════╣
║  Server ishga tushirilmoqda...           ║
║                                          ║
║  🌐 Sayt:  http://127.0.0.1:8000        ║
║  ⚡ Admin: http://127.0.0.1:8000/       ║
║            admin-panel/                  ║
║                                          ║
║  👤 Login:    admin                      ║
║  🔑 Parol:    admin123                   ║
╚══════════════════════════════════════════╝
""")

    run(f"{sys.executable} manage.py runserver")

if __name__ == '__main__':
    main()
