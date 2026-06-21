from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Farmer(db.Model):
    __tablename__ = 'Farmer'
    
    FarmerID = db.Column(db.Integer, primary_key=True)
    FarmerName = db.Column(db.String(100), nullable=False)
    Phone = db.Column(db.String(15), nullable=False)
    Address = db.Column(db.Text, nullable=False)
    LandArea = db.Column(db.String(50), nullable=False)  # E.g., "5 Acres"

    def to_dict(self):
        return {
            'FarmerID': self.FarmerID,
            'FarmerName': self.FarmerName,
            'Phone': self.Phone,
            'Address': self.Address,
            'LandArea': self.LandArea
        }


class Crop(db.Model):
    __tablename__ = 'Crop'
    
    CropID = db.Column(db.Integer, primary_key=True)
    CropName = db.Column(db.String(100), nullable=False)
    Season = db.Column(db.String(50), nullable=False)
    PlantationDate = db.Column(db.String(50), nullable=False) # E.g., "2026-06-01"
    HarvestDate = db.Column(db.String(50), nullable=False)    # E.g., "2026-10-15"
    ExpectedYield = db.Column(db.String(50), nullable=False)  # E.g., "500 Kg"

    def to_dict(self):
        return {
            'CropID': self.CropID,
            'CropName': self.CropName,
            'Season': self.Season,
            'PlantationDate': self.PlantationDate,
            'HarvestDate': self.HarvestDate,
            'ExpectedYield': self.ExpectedYield
        }


class Fertilizer(db.Model):
    __tablename__ = 'Fertilizer'
    
    FertilizerID = db.Column(db.Integer, primary_key=True)
    FertilizerName = db.Column(db.String(100), nullable=False)
    StockQuantity = db.Column(db.String(50), nullable=False)      # E.g., "100 bags"
    Cost = db.Column(db.Float, nullable=False)
    QuantityUsed = db.Column(db.String(50), nullable=False)       # E.g., "20 Kg"
    AppliedToCrop = db.Column(db.String(100), nullable=False)     # E.g., "Rice"
    UsageDate = db.Column(db.String(50), nullable=False)          # E.g., "2026-06-10"

    def to_dict(self):
        return {
            'FertilizerID': self.FertilizerID,
            'FertilizerName': self.FertilizerName,
            'StockQuantity': self.StockQuantity,
            'Cost': self.Cost,
            'QuantityUsed': self.QuantityUsed,
            'AppliedToCrop': self.AppliedToCrop,
            'UsageDate': self.UsageDate
        }


class Irrigation(db.Model):
    __tablename__ = 'Irrigation'
    
    IrrigationID = db.Column(db.Integer, primary_key=True)
    CropName = db.Column(db.String(100), nullable=False)
    IrrigationDate = db.Column(db.String(50), nullable=False)       # E.g., "2026-06-01"
    WaterUsage = db.Column(db.String(50), nullable=False)           # E.g., "500 Litres"

    def to_dict(self):
        return {
            'IrrigationID': self.IrrigationID,
            'CropName': self.CropName,
            'IrrigationDate': self.IrrigationDate,
            'WaterUsage': self.WaterUsage
        }


class Worker(db.Model):
    __tablename__ = 'Worker'
    
    WorkerID = db.Column(db.Integer, primary_key=True)
    WorkerName = db.Column(db.String(100), nullable=False)
    Phone = db.Column(db.String(15), nullable=False)
    DailyWage = db.Column(db.Float, nullable=False)
    AssignedTask = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            'WorkerID': self.WorkerID,
            'WorkerName': self.WorkerName,
            'Phone': self.Phone,
            'DailyWage': self.DailyWage,
            'AssignedTask': self.AssignedTask
        }


class Equipment(db.Model):
    __tablename__ = 'Equipment'
    
    EquipmentID = db.Column(db.Integer, primary_key=True)
    EquipmentName = db.Column(db.String(100), nullable=False)
    EquipmentType = db.Column(db.String(50), nullable=False)       # E.g., "Vehicle"
    PurchaseDate = db.Column(db.String(50), nullable=False)
    Status = db.Column(db.String(50), nullable=False)              # Available, In Use, Maintenance

    def to_dict(self):
        return {
            'EquipmentID': self.EquipmentID,
            'EquipmentName': self.EquipmentName,
            'EquipmentType': self.EquipmentType,
            'PurchaseDate': self.PurchaseDate,
            'Status': self.Status
        }


class Sale(db.Model):
    __tablename__ = 'Sales'
    
    SaleID = db.Column(db.Integer, primary_key=True)
    CustomerName = db.Column(db.String(100), nullable=False)
    CropName = db.Column(db.String(100), nullable=False)
    Quantity = db.Column(db.String(50), nullable=False)
    Amount = db.Column(db.Float, nullable=False)
    SaleDate = db.Column(db.String(50), nullable=False)            # E.g., "2026-06-01"

    def to_dict(self):
        return {
            'SaleID': self.SaleID,
            'CustomerName': self.CustomerName,
            'CropName': self.CropName,
            'Quantity': self.Quantity,
            'Amount': self.Amount,
            'SaleDate': self.SaleDate
        }