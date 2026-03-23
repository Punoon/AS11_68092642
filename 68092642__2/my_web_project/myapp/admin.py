from django.contrib import admin
from myapp.models import Person  # 1. Import Model ที่คุณสร้างไว้ (เปลี่ยนชื่อตามที่คุณตั้ง)

admin.site.register(Person) # 2. ลงทะเบียน Model เข้ากับหน้า Admin