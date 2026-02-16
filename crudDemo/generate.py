import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crudDemo.settings')

import django
django.setup()

from crudApp.models import Student
from faker import Faker
from random import randint

faker = Faker()

def populate(n=10):
    for i in range(n):
        fsno = randint(1, 1000)

        Student.objects.get_or_create(
            sno=fsno,
            defaults={
                'sname': faker.name(),
                'sclass': randint(1, 12),
                'saddress': faker.city(),
            }
        )

    print(f"{n} fake students added successfully!")

populate(11)
