class Config:

    SECRET_KEY = "farm-secret-key"

    SQLALCHEMY_DATABASE_URI = \
    "mysql+pymysql://root:Brunda%40123@localhost:3306/farm_management"

    SQLALCHEMY_TRACK_MODIFICATIONS = False