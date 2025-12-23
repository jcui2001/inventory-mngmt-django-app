from django.db import models

# Create your models here.
# This will be where we define our data model and schema

class InventoryItem(models.Model):
    ware_id = models.IntegerField()
    ware_height = models.FloatField(max_length=10)
    ware_width = models.FloatField(max_length=10)
    ware_depth = models.FloatField(max_length=10)
    ware_weight = models.FloatField(max_length=10)
    ware_class = models.CharField(max_length=64)
    ware_class_type = models.CharField(max_length=64)
    ware_desc = models.CharField(max_length=64)
    
    def __str__(self):
        return (
            f"Item ID: {self.id} \n" + 
            f"Item height {self.ware_height} \n" +
            f"Item width {self.ware_width} \n" +
            f"Item weight {self.ware_weight} \n" +
            f"Item class {self.ware_class} \n" +
            f"Item class type {self.ware_class_type} \n" +
            f"Item description {self.ware_desc} \n"
        )
                

    
