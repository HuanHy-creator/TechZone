from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name= "Tên sản phẩm")
    origin = models.CharField(max_length=50,default="Việt Nam", verbose_name="Xuất xứ")
    
    price = models.IntegerField(default=0 ,verbose_name= "Giá tiền")
    discount = models.IntegerField(default=0 , verbose_name= "Giảm giá %")
    sold_quantity = models.IntegerField(default=0,verbose_name="Đã bán" ) 

    image = models.ImageField(default=0 ,verbose_name="Ảnh minh họa")

    def __str__(self):
        return self.name