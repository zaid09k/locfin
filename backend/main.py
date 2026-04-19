"""
Location-Based Service Finder - FastAPI Backend
Main application entry point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from routes import services, health, locations

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Location-Based Service Finder",
    description="Find nearby services such as restaurants, hospitals, and ATMs",
    version="1.0.0"
)

# CORS Configuration
origins = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://localhost:5174",
    "http://localhost:8000",
    os.getenv("FRONTEND_URL", "http://localhost:3000"),
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(services.router, prefix="/api/services", tags=["services"])
app.include_router(locations.router, prefix="/api/locations", tags=["locations"])

# Create database tables
from database import engine
from models import Base
Base.metadata.create_all(bind=engine)

# Seed database with sample data
@app.on_event("startup")
async def startup_event():
    """Seed the database with sample data on startup"""
    from database import SessionLocal
    from models import Service
    
    db = SessionLocal()
    try:
        # Delete existing data and reseed
        db.query(Service).delete()
        db.commit()
        
        sample_services = [
            Service(
                name="Joe's Pizza",
                service_type="restaurant",
                latitude=40.7128,
                longitude=-74.0060,
                address="124 Fulton St",
                city="New York",
                state="NY",
                postal_code="10038",
                    phone="(212) 233-7000",
                    website="https://joespizzanyc.com",
                    description="Classic NYC pizza",
                    rating=4.5,
                    review_count=1230
                ),
            Service(
                name="Hospital for Special Surgery",
                service_type="hospital",
                latitude=40.7614,
                longitude=-73.9776,
                address="535 E 70th St",
                city="New York",
                state="NY",
                postal_code="10021",
                phone="(212) 606-1000",
                website="https://www.hss.edu",
                description="Orthopedic specialty hospital",
                rating=4.7,
                review_count=856
            ),
            Service(
                name="Chase ATM",
                service_type="atm",
                latitude=40.7169,
                longitude=-74.0074,
                address="270 Park Ave",
                city="New York",
                state="NY",
                postal_code="10017",
                description="Chase bank ATM",
                rating=4.2,
                review_count=45
            ),
            Service(
                name="CVS Pharmacy",
                service_type="pharmacy",
                latitude=40.7505,
                longitude=-73.9972,
                address="555 W 42nd St",
                city="New York",
                state="NY",
                postal_code="10036",
                phone="(212) 262-0373",
                website="https://www.cvs.com",
                description="Pharmacy and retail store",
                rating=3.8,
                review_count=320
            ),
            # Los Angeles services
            Service(
                name="In-N-Out Burger",
                service_type="restaurant",
                latitude=34.0522,
                longitude=-118.2437,
                address="700 S Alameda St",
                city="Los Angeles",
                state="CA",
                postal_code="90021",
                phone="(800) 786-1000",
                website="https://www.in-n-out.com",
                description="Fast food burger chain",
                rating=4.3,
                review_count=2500
            ),
            Service(
                name="Cedars-Sinai Medical Center",
                service_type="hospital",
                latitude=34.0751,
                longitude=-118.3797,
                address="8700 Beverly Blvd",
                city="Los Angeles",
                state="CA",
                postal_code="90048",
                phone="(310) 423-3277",
                website="https://www.cedars-sinai.org",
                description="Major medical center",
                rating=4.1,
                review_count=1200
            ),
            Service(
                name="Shell Gas Station",
                service_type="gas_station",
                latitude=34.0522,
                longitude=-118.2437,
                address="123 Main St",
                city="Los Angeles",
                state="CA",
                postal_code="90012",
                description="Gas station with convenience store",
                rating=3.9,
                review_count=150
            ),
            Service(
                name="Bank of America ATM",
                service_type="atm",
                latitude=34.0522,
                longitude=-118.2437,
                address="456 Elm St",
                city="Los Angeles",
                state="CA",
                postal_code="90013",
                description="Bank ATM",
                rating=4.0,
                review_count=80
            ),
            # Chicago services
            Service(
                name="Giordano's Pizza",
                service_type="restaurant",
                latitude=41.8781,
                longitude=-87.6298,
                address="730 N Rush St",
                city="Chicago",
                state="IL",
                postal_code="60611",
                phone="(312) 951-0747",
                website="https://giordanos.com",
                description="Deep dish pizza restaurant",
                rating=4.4,
                review_count=1800
            ),
            Service(
                name="Rush University Medical Center",
                service_type="hospital",
                latitude=41.8740,
                longitude=-87.6278,
                address="1653 W Congress Pkwy",
                city="Chicago",
                state="IL",
                postal_code="60612",
                phone="(312) 942-5000",
                website="https://www.rush.edu",
                description="Teaching hospital",
                rating=4.2,
                review_count=950
            ),
            Service(
                name="BP Gas Station",
                service_type="gas_station",
                latitude=41.8781,
                longitude=-87.6298,
                address="789 Michigan Ave",
                city="Chicago",
                state="IL",
                postal_code="60601",
                description="Gas station",
                rating=3.7,
                review_count=200
            ),
            Service(
                name="Walgreens Pharmacy",
                service_type="pharmacy",
                latitude=41.8781,
                longitude=-87.6298,
                address="321 State St",
                city="Chicago",
                state="IL",
                postal_code="60604",
                phone="(312) 555-0123",
                website="https://www.walgreens.com",
                description="Pharmacy chain",
                rating=3.5,
                review_count=400
            ),
            # Houston services
            Service(
                name="Goode Company Seafood",
                service_type="restaurant",
                latitude=29.7604,
                longitude=-95.3698,
                address="5109 Kirby Dr",
                city="Houston",
                state="TX",
                postal_code="77098",
                phone="(713) 522-2530",
                website="https://www.goodecompany.com",
                description="Texas seafood restaurant",
                rating=4.6,
                review_count=1400
            ),
            Service(
                name="Texas Children's Hospital",
                service_type="hospital",
                latitude=29.7108,
                longitude=-95.3971,
                address="6621 Fannin St",
                city="Houston",
                state="TX",
                postal_code="77030",
                phone="(832) 824-1000",
                website="https://www.texaschildrens.org",
                description="Children's hospital",
                rating=4.5,
                review_count=1100
            ),
            Service(
                name="Exxon Gas Station",
                service_type="gas_station",
                latitude=29.7604,
                longitude=-95.3698,
                address="1001 Main St",
                city="Houston",
                state="TX",
                postal_code="77002",
                description="Gas station",
                rating=3.8,
                review_count=120
            ),
            Service(
                name="CVS Pharmacy",
                service_type="pharmacy",
                latitude=29.7604,
                longitude=-95.3698,
                address="2000 Texas St",
                city="Houston",
                state="TX",
                postal_code="77003",
                phone="(713) 555-0456",
                website="https://www.cvs.com",
                description="Pharmacy",
                rating=3.9,
                review_count=350
            ),
            # Mumbai services
            Service(
                name="Gateway of India",
                service_type="palace",
                latitude=18.9220,
                longitude=72.8347,
                address="Apollo Bandar",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400001",
                description="Historic monument and architectural marvel",
                rating=4.5,
                review_count=5000
            ),
            Service(
                name="Taj Mahal Palace",
                service_type="palace",
                latitude=18.9217,
                longitude=72.8332,
                address="Apollo Bunder",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400001",
                phone="(022) 6665-3366",
                website="https://www.tajhotels.com",
                description="Luxury hotel and palace",
                rating=4.7,
                review_count=3000
            ),
            Service(
                name="Antilia",
                service_type="palace",
                latitude=19.1298,
                longitude=72.8258,
                address="Altamount Road",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400026",
                description="Private residence, one of the most expensive homes",
                rating=4.2,
                review_count=800
            ),
            Service(
                name="Victoria Terminus",
                service_type="palace",
                latitude=18.9402,
                longitude=72.8354,
                address="Chhatrapati Shivaji Terminus",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400001",
                description="Historic railway station with Gothic architecture",
                rating=4.4,
                review_count=2500
            ),
            Service(
                name="Trishna Restaurant",
                service_type="restaurant",
                latitude=19.0638,
                longitude=72.8296,
                address="Fort",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400001",
                phone="(022) 2267-0123",
                website="https://www.trishna.co.in",
                description="Seafood restaurant",
                rating=4.6,
                review_count=1200
            ),
            Service(
                name="Lilavati Hospital",
                service_type="hospital",
                latitude=19.1197,
                longitude=72.8464,
                address="A-791, Bandra Reclamation",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400050",
                phone="(022) 2675-1000",
                website="https://www.lilavatihospital.com",
                description="Multi-specialty hospital",
                rating=4.3,
                review_count=1500
            ),
            Service(
                name="Indian Oil Petrol Pump",
                service_type="gas_station",
                latitude=19.0760,
                longitude=72.8777,
                address="Mahalaxmi",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400011",
                description="Petrol station",
                rating=3.8,
                review_count=400
            ),
            Service(
                name="HDFC Bank ATM",
                service_type="atm",
                latitude=18.9220,
                longitude=72.8347,
                address="Colaba",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400005",
                description="Bank ATM",
                rating=4.0,
                review_count=200
            ),
            Service(
                name="Apollo Pharmacy",
                service_type="pharmacy",
                latitude=19.0760,
                longitude=72.8777,
                address="Dadar",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400014",
                phone="(022) 2416-1234",
                website="https://www.apollopharmacy.in",
                description="Pharmacy chain",
                rating=3.9,
                review_count=600
            ),
            Service(
                name="Leopold Cafe",
                service_type="restaurant",
                latitude=18.9230,
                longitude=72.8318,
                address="Colaba Causeway",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400001",
                phone="(022) 2202-0131",
                website="https://leopoldcafe.com",
                description="Popular cafe and bar",
                rating=4.4,
                review_count=3500
            ),
            Service(
                name="Britannia & Co. Restaurant",
                service_type="restaurant",
                latitude=18.9344,
                longitude=72.8368,
                address="Ballard Estate",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400001",
                phone="(022) 2261-5264",
                description="Iconic Parsi restaurant",
                rating=4.5,
                review_count=1800
            ),
            Service(
                name="Breach Candy Hospital",
                service_type="hospital",
                latitude=18.9715,
                longitude=72.8048,
                address="Bhulabhai Desai Marg",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400026",
                phone="(022) 2366-7788",
                website="https://www.breachcandyhospital.org",
                description="Premium healthcare facility",
                rating=4.2,
                review_count=1100
            ),
            Service(
                name="Bombay Hospital",
                service_type="hospital",
                latitude=18.9398,
                longitude=72.8286,
                address="New Marine Lines",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400020",
                phone="(022) 2206-7676",
                website="https://www.bombayhospital.com",
                description="Trust hospital",
                rating=4.0,
                review_count=900
            ),
            Service(
                name="SBI ATM",
                service_type="atm",
                latitude=19.0596,
                longitude=72.8295,
                address="Bandra West",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400050",
                description="State Bank of India ATM",
                rating=3.8,
                review_count=150
            ),
            Service(
                name="ICICI Bank ATM",
                service_type="atm",
                latitude=18.9256,
                longitude=72.8242,
                address="Nariman Point",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400021",
                description="ICICI Bank ATM",
                rating=4.1,
                review_count=120
            ),
            Service(
                name="Wellness Forever",
                service_type="pharmacy",
                latitude=19.1176,
                longitude=72.8340,
                address="Juhu",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400049",
                phone="(022) 2661-1234",
                website="https://wellnessforever.com",
                description="24x7 Pharmacy",
                rating=4.3,
                review_count=850
            ),
            Service(
                name="Bharat Petroleum",
                service_type="gas_station",
                latitude=19.0728,
                longitude=72.8826,
                address="Kurla",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400070",
                description="Fuel station",
                rating=3.9,
                review_count=320
            ),
            Service(
                name="The Oberoi",
                service_type="hotel",
                latitude=18.9268,
                longitude=72.8206,
                address="Nariman Point",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400021",
                phone="(022) 6632-5757",
                website="https://www.oberoihotels.com",
                description="Luxury sea-facing hotel",
                rating=4.8,
                review_count=4200
            ),
            Service(
                name="Trident Hotel",
                service_type="hotel",
                latitude=18.9272,
                longitude=72.8211,
                address="Nariman Point",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400021",
                phone="(022) 6632-4343",
                website="https://www.tridenthotels.com",
                description="Premium hotel",
                rating=4.6,
                review_count=3800
            ),
            Service(
                name="BMC Public Parking",
                service_type="parking",
                latitude=18.9322,
                longitude=72.8288,
                address="Churchgate",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400020",
                description="Multi-level parking",
                rating=3.5,
                review_count=400
            ),
            Service(
                name="CR2 Mall Parking",
                service_type="parking",
                latitude=18.9248,
                longitude=72.8245,
                address="Nariman Point",
                city="Mumbai",
                state="Maharashtra",
                postal_code="400021",
                description="Mall basement parking",
                rating=4.0,
                review_count=250
            )
        ]

        # Generate 11 additional services for each service type in Mumbai using genuine names
        mumbai_genuine_names = {
            'restaurant': [
                "Mahesh Lunch Home", "Peshawri", "The Bombay Canteen", "Khyber", 
                "Wasabi By Morimoto", "San-Qi", "Shree Thaker Bhojanalay", 
                "Bademiya", "Gajalee", "Ziya", "Yauatcha", "Leopold Cafe",
                "Britannia & Co.", "Cafe Mondegar", "Joey's Pizza", "Kyani & Co."
            ],
            'hospital': [
                "Hinduja Hospital", "Kokilaben Ambani Hospital", "Nanavati Max Hospital",
                "Reliance Foundation Hospital", "Tata Memorial Hospital", "Fortis Hospital",
                "SL Raheja Hospital", "Jaslok Hospital", "Global Hospital",
                "Holy Family Hospital", "Wockhardt Hospital", "Breach Candy Hospital",
                "Bombay Hospital", "Lilavati Hospital"
            ],
            'atm': [
                "State Bank of India ATM", "HDFC Bank ATM", "ICICI Bank ATM",
                "Axis Bank ATM", "Kotak Mahindra ATM", "Bank of Baroda ATM",
                "Punjab National Bank ATM", "IndusInd Bank ATM", "Yes Bank ATM",
                "Canara Bank ATM", "Union Bank ATM", "Standard Chartered ATM"
            ],
            'pharmacy': [
                "Apollo Pharmacy", "Wellness Forever", "Noble Plus",
                "Frank Ross Pharmacy", "Pharmeasy Store", "Netmeds Store",
                "MedPlus", "Guardian Pharmacy", "Relief Chemists",
                "National Chemists", "LifeCare Medical", "Noble Medicals"
            ],
            'gas_station': [
                "Bharat Petroleum", "Indian Oil", "Hindustan Petroleum",
                "Shell Petrol Pump", "Reliance Petroleum", "Jio-bp Mobility Station",
                "Nayara Energy", "Mahanagar Gas CNG Station", "HP Auto Care Centre",
                "BPCL Petrol Pump", "Indian Oil COCO"
            ],
            'parking': [
                "BMC Public Parking", "CR2 Mall Parking", "Palladium Mall Parking",
                "Inorbit Mall Parking", "Phoenix Marketcity Parking", "Airport Multi-Level Parking",
                "Bandra Kurla Complex Parking", "Colaba Causeway Pay & Park", "Marine Drive Pay & Park",
                "CSMT Station Parking", "Dadar Station Parking"
            ],
            'hotel': [
                "The Taj Mahal Palace", "The Oberoi Mumbai", "Trident Nariman Point",
                "ITC Maratha", "JW Marriott Mumbai Juhu", "The St. Regis Mumbai",
                "Taj Lands End", "Four Seasons Hotel", "Sahara Star",
                "Sofitel Mumbai BKC", "Grand Hyatt Mumbai", "Leela Mumbai"
            ],
            'palace': [
                "Gateway of India", "Chhatrapati Shivaji Maharaj Terminus", "Elephanta Caves",
                "Global Vipassana Pagoda", "Haji Ali Dargah", "Mount Mary Church",
                "Rajabai Clock Tower", "Mani Bhavan Gandhi Museum", "Siddhivinayak Temple",
                "ISKCON Temple Juhu", "Flora Fountain", "Bandra-Worli Sea Link"
            ],
            'mall': [
                "High Street Phoenix", "Palladium Mall", "Inorbit Mall", "Infiniti Mall",
                "R-City Mall", "Oberoi Mall", "Phoenix Marketcity", "Viviana Mall",
                "Growel's 101", "Hub Mall"
            ],
            'college': [
                "St. Xavier's College", "Mithibai College", "Sophia College",
                "H.R. College", "Wilson College", "Elphinstone College",
                "Jai Hind College", "IIT Bombay", "VJTI Mumbai", "NMIMS"
            ],
            'park': [
                "Sanjay Gandhi National Park", "Priyadarshini Park", "Hanging Gardens",
                "Kamala Nehru Park", "Shivaji Park", "Five Gardens", "Horniman Circle Garden"
            ]
        }
        
        mumbai_service_types = ['restaurant', 'hospital', 'atm', 'pharmacy', 'gas_station', 'parking', 'hotel', 'palace', 'mall', 'college', 'park']
        for s_type in mumbai_service_types:
            for i, name in enumerate(mumbai_genuine_names[s_type]):
                # Spread them around Mumbai center (19.0760, 72.8777)
                lat_offset = (i % 4 - 1.5) * 0.02
                lng_offset = (i // 3 - 1.5) * 0.02
                sample_services.append(
                    Service(
                        name=name,
                        service_type=s_type,
                        latitude=19.0760 + lat_offset,
                        longitude=72.8777 + lng_offset,
                        address=f"{name} Location, Mumbai",
                        city="Mumbai",
                        state="Maharashtra",
                        postal_code=f"4000{(i+1):02d}",
                        description=f"A popular {s_type.replace('_', ' ')} located in Mumbai",
                        rating=round(3.8 + (i % 10) * 0.1, 1),
                        review_count=100 + i * 150
                    )
                )

        db.add_all(sample_services)
        db.commit()
        print(f"Sample data seeded successfully. Seeded {len(sample_services)} services.")
        for s in sample_services[:5]:
            print(f"  - Seeded: {s.name}")
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Location-Based Service Finder API v1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8001)),
        reload=os.getenv("ENVIRONMENT", "development") == "development"
    )
