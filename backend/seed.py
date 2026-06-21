from app import app
from models import db, Farmer, Crop, Fertilizer, Irrigation, Worker, Equipment, Sale

def seed_db():
    print("Re-creating Database tables...")
    # Disable foreign key checks to handle drops of old schema constraints
    with db.engine.begin() as connection:
        connection.execute(db.text("SET FOREIGN_KEY_CHECKS = 0;"))
        db.metadata.drop_all(bind=connection)
        db.metadata.create_all(bind=connection)
        connection.execute(db.text("SET FOREIGN_KEY_CHECKS = 1;"))
    print("Tables created successfully.")

    # 1. Farmers Seed Data (25 Farmers)
    if Farmer.query.count() == 0:
        print("Seeding Farmers...")
        farmers = [
            Farmer(FarmerID=1, FarmerName='Ramesh Patel', Phone='9876543210', Address='Plot 4, Green Valley', LandArea='5 Acres'),
            Farmer(FarmerID=2, FarmerName='Suresh Kumar', Phone='9876541230', Address='Near River Canal, Ward 2', LandArea='3 Acres'),
            Farmer(FarmerID=3, FarmerName='Amit Singh', Phone='9812345678', Address='Village North, Sector A', LandArea='6 Acres'),
            Farmer(FarmerID=4, FarmerName='Vijay Sharma', Phone='9823456789', Address='Main Road, Village Crossing', LandArea='4.5 Acres'),
            Farmer(FarmerID=5, FarmerName='Rahul Verma', Phone='9834567890', Address='Farm Road, Block B', LandArea='8 Acres'),
            Farmer(FarmerID=6, FarmerName='Sunil Yadav', Phone='9845678901', Address='Canal Bank, Block C', LandArea='2 Acres'),
            Farmer(FarmerID=7, FarmerName='Rajesh Goud', Phone='9856789012', Address='South Fields, Sector D', LandArea='10 Acres'),
            Farmer(FarmerID=8, FarmerName='Anil Reddy', Phone='9867890123', Address='Highway Side, Ward 5', LandArea='7 Acres'),
            Farmer(FarmerID=9, FarmerName='Mahesh Babu', Phone='9878901234', Address='Hill View Farm', LandArea='4 Acres'),
            Farmer(FarmerID=10, FarmerName='Sanjay Dutt', Phone='9889012345', Address='Valley View, Block A', LandArea='3.5 Acres')
        ]
        # Append up to 25 farmers
        for i in range(11, 26):
            farmers.append(Farmer(
                FarmerID=i,
                FarmerName=f'Farmer {i}',
                Phone=f'989012{300 + i}',
                Address=f'Village Sector {chr(65 + (i % 6))}',
                LandArea=f'{(2 + (i % 8) * 1.5):.1f} Acres'
            ))
        db.session.bulk_save_objects(farmers)
        db.session.commit()
        print(f"Farmers seeded: {len(farmers)}")

    # 2. Crops Seed Data (12 Crops)
    if Crop.query.count() == 0:
        print("Seeding Crops...")
        crops = [
            Crop(CropID=1, CropName='Rice', Season='Kharif', PlantationDate='2026-06-01', HarvestDate='2026-10-15', ExpectedYield='500 Kg'),
            Crop(CropID=2, CropName='Wheat', Season='Rabi', PlantationDate='2026-11-15', HarvestDate='2027-03-15', ExpectedYield='400 Kg'),
            Crop(CropID=3, CropName='Maize', Season='Kharif', PlantationDate='2026-06-10', HarvestDate='2026-10-20', ExpectedYield='600 Kg'),
            Crop(CropID=4, CropName='Cotton', Season='Kharif', PlantationDate='2026-05-20', HarvestDate='2026-11-30', ExpectedYield='350 Kg'),
            Crop(CropID=5, CropName='Sugarcane', Season='Annual', PlantationDate='2026-03-01', HarvestDate='2027-02-28', ExpectedYield='2500 Kg'),
            Crop(CropID=6, CropName='Barley', Season='Rabi', PlantationDate='2026-11-01', HarvestDate='2027-04-10', ExpectedYield='300 Kg')
        ]
        # Append up to 12 crops
        crop_names = ['Millet', 'Mustard', 'Gram', 'Groundnut', 'Soybean', 'Potato']
        for i in range(7, 13):
            crops.append(Crop(
                CropID=i,
                CropName=crop_names[i - 7],
                Season='Rabi' if i % 2 == 0 else 'Kharif',
                PlantationDate='2026-06-15',
                HarvestDate='2026-10-30',
                ExpectedYield=f'{200 + (i * 35)} Kg'
            ))
        db.session.bulk_save_objects(crops)
        db.session.commit()
        print(f"Crops seeded: {len(crops)}")

    # 3. Workers Seed Data (18 Workers)
    if Worker.query.count() == 0:
        print("Seeding Workers...")
        workers = [
            Worker(WorkerID=1, WorkerName='Raj Kumar', Phone='9876543210', DailyWage=700.0, AssignedTask='Ploughing Fields'),
            Worker(WorkerID=2, WorkerName='Karan Singh', Phone='9123456780', DailyWage=650.0, AssignedTask='Sowing Seeds'),
            Worker(WorkerID=3, WorkerName='Ravi Kumar', Phone='9234567801', DailyWage=600.0, AssignedTask='Irrigation Support'),
            Worker(WorkerID=4, WorkerName='Anil Lal', Phone='9345678012', DailyWage=680.0, AssignedTask='Fertilizer Application'),
            Worker(WorkerID=5, WorkerName='Sunita Devi', Phone='9456780123', DailyWage=620.0, AssignedTask='Harvesting')
        ]
        tasks = ['Weeding', 'Pest Control', 'Sorting Crops', 'Loading Trucks', 'Equipment Cleaning']
        for i in range(6, 19):
            workers.append(Worker(
                WorkerID=i,
                WorkerName=f'Worker {i}',
                Phone=f'956780{100 + i}',
                DailyWage=float(500 + (i * 15)),
                AssignedTask=tasks[i % len(tasks)]
            ))
        db.session.bulk_save_objects(workers)
        db.session.commit()
        print(f"Workers seeded: {len(workers)}")

    # 4. Sales Seed Data (Totaling ₹50,000 exactly)
    if Sale.query.count() == 0:
        print("Seeding Sales...")
        sales = [
            Sale(SaleID=1, CustomerName='Kumar Traders', CropName='Rice', Quantity='500 Kg', Amount=15000.0, SaleDate='2026-06-01'),
            Sale(SaleID=2, CustomerName='Sharma Mandi', CropName='Wheat', Quantity='400 Kg', Amount=12000.0, SaleDate='2026-06-03'),
            Sale(SaleID=3, CustomerName='Singh & Sons', CropName='Maize', Quantity='400 Kg', Amount=10000.0, SaleDate='2026-06-04'),
            Sale(SaleID=4, CustomerName='Patel Co-Op', CropName='Cotton', Quantity='300 Kg', Amount=13000.0, SaleDate='2026-06-05')
        ]
        db.session.bulk_save_objects(sales)
        db.session.commit()
        print(f"Sales seeded: {len(sales)}")

    # 5. Fertilizers Seed Data
    if Fertilizer.query.count() == 0:
        print("Seeding Fertilizers...")
        fertilizers = [
            Fertilizer(FertilizerID=1, FertilizerName='Urea', StockQuantity='100 bags', Cost=500.0, QuantityUsed='20 Kg', AppliedToCrop='Rice', UsageDate='2026-06-10'),
            Fertilizer(FertilizerID=2, FertilizerName='DAP (Di-Ammonium Phosphate)', StockQuantity='50 bags', Cost=1200.0, QuantityUsed='15 Kg', AppliedToCrop='Wheat', UsageDate='2026-06-12'),
            Fertilizer(FertilizerID=3, FertilizerName='NPK Complex', StockQuantity='80 bags', Cost=950.0, QuantityUsed='30 Kg', AppliedToCrop='Maize', UsageDate='2026-06-14'),
            Fertilizer(FertilizerID=4, FertilizerName='Organic Compost', StockQuantity='200 bags', Cost=250.0, QuantityUsed='50 Kg', AppliedToCrop='Cotton', UsageDate='2026-06-15')
        ]
        db.session.bulk_save_objects(fertilizers)
        db.session.commit()
        print(f"Fertilizers seeded: {len(fertilizers)}")

    # 6. Irrigation Seed Data
    if Irrigation.query.count() == 0:
        print("Seeding Irrigation Logs...")
        irrigation_logs = [
            Irrigation(IrrigationID=1, CropName='Rice', IrrigationDate='2026-06-01', WaterUsage='500 Litres'),
            Irrigation(IrrigationID=2, CropName='Wheat', IrrigationDate='2026-06-03', WaterUsage='350 Litres'),
            Irrigation(IrrigationID=3, CropName='Sugarcane', IrrigationDate='2026-06-04', WaterUsage='1200 Litres'),
            Irrigation(IrrigationID=4, CropName='Cotton', IrrigationDate='2026-06-05', WaterUsage='400 Litres')
        ]
        db.session.bulk_save_objects(irrigation_logs)
        db.session.commit()
        print(f"Irrigation logs seeded: {len(irrigation_logs)}")

    # 7. Equipment Seed Data
    if Equipment.query.count() == 0:
        print("Seeding Equipment...")
        equipment = [
            Equipment(EquipmentID=1, EquipmentName='John Deere Tractor', EquipmentType='Vehicle', PurchaseDate='2024-03-15', Status='Available'),
            Equipment(EquipmentID=2, EquipmentName='Power Harvester', EquipmentType='Machinery', PurchaseDate='2025-05-10', Status='In Use'),
            Equipment(EquipmentID=3, EquipmentName='Drip Irrigation Controller', EquipmentType='System', PurchaseDate='2023-11-20', Status='Available'),
            Equipment(EquipmentID=4, EquipmentName='Rotavator Plough', EquipmentType='Attachment', PurchaseDate='2025-01-08', Status='Maintenance')
        ]
        db.session.bulk_save_objects(equipment)
        db.session.commit()
        print(f"Equipment seeded: {len(equipment)}")

    print("Database seeding completed successfully.")

if __name__ == '__main__':
    with app.app_context():
        seed_db()
