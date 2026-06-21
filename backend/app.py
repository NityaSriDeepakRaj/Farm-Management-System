import os
from flask import Flask, jsonify, request, send_from_directory, abort
from flask_cors import CORS
from config import Config
from models import db, Farmer, Crop, Fertilizer, Irrigation, Worker, Equipment, Sale

# Initialize Flask App
app = Flask(__name__)
app.config.from_object(Config)

# Enable CORS for frontend API calls
CORS(app)

FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

print("Database URI Configured:", app.config['SQLALCHEMY_DATABASE_URI'])

# Initialize SQLAlchemy
db.init_app(app)


# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'success',
        'message': 'Farm Management System API is running.'
    })


# ----------------------------------------------------
# Global Statistics API
# ----------------------------------------------------
@app.route('/api/stats', methods=['GET'])
@app.route('/api/dashboard', methods=['GET'])
def get_stats():
    try:
        farmers_count = Farmer.query.count()
        crops_count = Crop.query.count()
        workers_count = Worker.query.count()
        
        # Calculate sum of sales
        all_sales = Sale.query.all()
        total_sales = sum(sale.Amount for sale in all_sales)

        return jsonify({
            'totalFarmers': farmers_count,
            'totalCrops': crops_count,
            'totalWorkers': workers_count,
            'totalSales': total_sales
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ----------------------------------------------------
# Farmer Management APIs
# ----------------------------------------------------
@app.route('/api/farmers', methods=['GET', 'POST'])
def handle_farmers():
    if request.method == 'GET':
        farmers = Farmer.query.all()
        return jsonify([f.to_dict() for f in farmers])
        
    elif request.method == 'POST':
        data = request.json
        try:
            new_farmer = Farmer(
                FarmerName=data['FarmerName'],
                Phone=data['Phone'],
                Address=data['Address'],
                LandArea=data['LandArea']
            )
            db.session.add(new_farmer)
            db.session.commit()
            return jsonify({'status': 'success', 'data': new_farmer.to_dict()}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/farmers/<int:id>', methods=['DELETE'])
def delete_farmer(id):
    farmer = Farmer.query.get(id)
    if not farmer:
        return jsonify({'status': 'error', 'message': 'Farmer not found'}), 404
    try:
        db.session.delete(farmer)
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Farmer deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ----------------------------------------------------
# Crop Management APIs
# ----------------------------------------------------
@app.route('/api/crops', methods=['GET', 'POST'])
def handle_crops():
    if request.method == 'GET':
        crops = Crop.query.all()
        return jsonify([c.to_dict() for c in crops])
        
    elif request.method == 'POST':
        data = request.json
        try:
            new_crop = Crop(
                CropName=data['CropName'],
                Season=data['Season'],
                PlantationDate=data['PlantationDate'],
                HarvestDate=data['HarvestDate'],
                ExpectedYield=data['ExpectedYield']
            )
            db.session.add(new_crop)
            db.session.commit()
            return jsonify({'status': 'success', 'data': new_crop.to_dict()}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/crops/<int:id>', methods=['DELETE'])
def delete_crop(id):
    crop = Crop.query.get(id)
    if not crop:
        return jsonify({'status': 'error', 'message': 'Crop not found'}), 404
    try:
        db.session.delete(crop)
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Crop deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ----------------------------------------------------
# Fertilizer Management APIs
# ----------------------------------------------------
@app.route('/api/fertilizers', methods=['GET', 'POST'])
def handle_fertilizers():
    if request.method == 'GET':
        fertilizers = Fertilizer.query.all()
        return jsonify([f.to_dict() for f in fertilizers])
        
    elif request.method == 'POST':
        data = request.json
        try:
            new_fert = Fertilizer(
                FertilizerName=data['FertilizerName'],
                StockQuantity=data['StockQuantity'],
                Cost=float(data['Cost']),
                QuantityUsed=data['QuantityUsed'],
                AppliedToCrop=data['AppliedToCrop'],
                UsageDate=data['UsageDate']
            )
            db.session.add(new_fert)
            db.session.commit()
            return jsonify({'status': 'success', 'data': new_fert.to_dict()}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/fertilizers/<int:id>', methods=['DELETE'])
def delete_fertilizer(id):
    fert = Fertilizer.query.get(id)
    if not fert:
        return jsonify({'status': 'error', 'message': 'Fertilizer not found'}), 404
    try:
        db.session.delete(fert)
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Fertilizer deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ----------------------------------------------------
# Irrigation Management APIs
# ----------------------------------------------------
@app.route('/api/irrigation', methods=['GET', 'POST'])
def handle_irrigation():
    if request.method == 'GET':
        logs = Irrigation.query.all()
        return jsonify([i.to_dict() for i in logs])
        
    elif request.method == 'POST':
        data = request.json
        try:
            new_log = Irrigation(
                CropName=data['CropName'],
                IrrigationDate=data['IrrigationDate'],
                WaterUsage=data['WaterUsage']
            )
            db.session.add(new_log)
            db.session.commit()
            return jsonify({'status': 'success', 'data': new_log.to_dict()}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/irrigation/<int:id>', methods=['DELETE'])
def delete_irrigation(id):
    log = Irrigation.query.get(id)
    if not log:
        return jsonify({'status': 'error', 'message': 'Irrigation log not found'}), 404
    try:
        db.session.delete(log)
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Irrigation log deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ----------------------------------------------------
# Worker Management APIs
# ----------------------------------------------------
@app.route('/api/workers', methods=['GET', 'POST'])
def handle_workers():
    if request.method == 'GET':
        workers = Worker.query.all()
        return jsonify([w.to_dict() for w in workers])
        
    elif request.method == 'POST':
        data = request.json
        try:
            new_worker = Worker(
                WorkerName=data['WorkerName'],
                Phone=data['Phone'],
                DailyWage=float(data['DailyWage']),
                AssignedTask=data['AssignedTask']
            )
            db.session.add(new_worker)
            db.session.commit()
            return jsonify({'status': 'success', 'data': new_worker.to_dict()}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/workers/<int:id>', methods=['DELETE'])
def delete_worker(id):
    worker = Worker.query.get(id)
    if not worker:
        return jsonify({'status': 'error', 'message': 'Worker not found'}), 404
    try:
        db.session.delete(worker)
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Worker deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ----------------------------------------------------
# Equipment Management APIs
# ----------------------------------------------------
@app.route('/api/equipment', methods=['GET', 'POST'])
def handle_equipment():
    if request.method == 'GET':
        equipment = Equipment.query.all()
        return jsonify([e.to_dict() for e in equipment])
        
    elif request.method == 'POST':
        data = request.json
        try:
            new_eq = Equipment(
                EquipmentName=data['EquipmentName'],
                EquipmentType=data['EquipmentType'],
                PurchaseDate=data['PurchaseDate'],
                Status=data['Status']
            )
            db.session.add(new_eq)
            db.session.commit()
            return jsonify({'status': 'success', 'data': new_eq.to_dict()}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/equipment/<int:id>', methods=['DELETE'])
def delete_equipment(id):
    eq = Equipment.query.get(id)
    if not eq:
        return jsonify({'status': 'error', 'message': 'Equipment not found'}), 404
    try:
        db.session.delete(eq)
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Equipment deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ----------------------------------------------------
# Sales Management APIs
# ----------------------------------------------------
@app.route('/api/sales', methods=['GET', 'POST'])
def handle_sales():
    if request.method == 'GET':
        sales = Sale.query.all()
        return jsonify([s.to_dict() for s in sales])
        
    elif request.method == 'POST':
        data = request.json
        try:
            new_sale = Sale(
                CustomerName=data['CustomerName'],
                CropName=data['CropName'],
                Quantity=data['Quantity'],
                Amount=float(data['Amount']),
                SaleDate=data['SaleDate']
            )
            db.session.add(new_sale)
            db.session.commit()
            return jsonify({'status': 'success', 'data': new_sale.to_dict()}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/sales/<int:id>', methods=['DELETE'])
def delete_sale(id):
    sale = Sale.query.get(id)
    if not sale:
        return jsonify({'status': 'error', 'message': 'Sale not found'}), 404
    try:
        db.session.delete(sale)
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Sale deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500


# Serve frontend pages and assets (must be registered after API routes)
@app.route('/')
def serve_root():
    return send_from_directory(FRONTEND_DIR, 'login.html')


@app.route('/<path:path>')
def serve_frontend(path):
    if path.startswith('api/'):
        abort(404)
    file_path = os.path.join(FRONTEND_DIR, path)
    if os.path.isfile(file_path):
        return send_from_directory(FRONTEND_DIR, path)
    abort(404)


# Run app server
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
