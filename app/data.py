BUSINESS_HOURS = {

    # ─── FOOD & DINING ───────────────────────────────────────────────
    "restaurant": {
        "label": "Restaurant",
        "category": "food",
        "notes": "Hours vary widely. Fast food often open earlier/later.",
        "hours": {
            "monday":    {"open": "11:00", "close": "22:00", "closed": False},
            "tuesday":   {"open": "11:00", "close": "22:00", "closed": False},
            "wednesday": {"open": "11:00", "close": "22:00", "closed": False},
            "thursday":  {"open": "11:00", "close": "22:00", "closed": False},
            "friday":    {"open": "11:00", "close": "23:00", "closed": False},
            "saturday":  {"open": "11:00", "close": "23:00", "closed": False},
            "sunday":    {"open": "12:00", "close": "21:00", "closed": False},
        }
    },
    "cafe": {
        "label": "Cafe / Coffee Shop",
        "category": "food",
        "notes": "Many cafes close earlier in the afternoon.",
        "hours": {
            "monday":    {"open": "07:00", "close": "18:00", "closed": False},
            "tuesday":   {"open": "07:00", "close": "18:00", "closed": False},
            "wednesday": {"open": "07:00", "close": "18:00", "closed": False},
            "thursday":  {"open": "07:00", "close": "18:00", "closed": False},
            "friday":    {"open": "07:00", "close": "18:00", "closed": False},
            "saturday":  {"open": "08:00", "close": "17:00", "closed": False},
            "sunday":    {"open": "09:00", "close": "16:00", "closed": False},
        }
    },
    "fast_food": {
        "label": "Fast Food",
        "category": "food",
        "notes": "Many fast food chains operate 24/7 or until midnight.",
        "hours": {
            "monday":    {"open": "06:00", "close": "23:00", "closed": False},
            "tuesday":   {"open": "06:00", "close": "23:00", "closed": False},
            "wednesday": {"open": "06:00", "close": "23:00", "closed": False},
            "thursday":  {"open": "06:00", "close": "23:00", "closed": False},
            "friday":    {"open": "06:00", "close": "00:00", "closed": False},
            "saturday":  {"open": "06:00", "close": "00:00", "closed": False},
            "sunday":    {"open": "07:00", "close": "23:00", "closed": False},
        }
    },
    "bakery": {
        "label": "Bakery",
        "category": "food",
        "notes": "Bakeries often open early and sell out by afternoon.",
        "hours": {
            "monday":    {"open": "06:00", "close": "17:00", "closed": False},
            "tuesday":   {"open": "06:00", "close": "17:00", "closed": False},
            "wednesday": {"open": "06:00", "close": "17:00", "closed": False},
            "thursday":  {"open": "06:00", "close": "17:00", "closed": False},
            "friday":    {"open": "06:00", "close": "17:00", "closed": False},
            "saturday":  {"open": "07:00", "close": "15:00", "closed": False},
            "sunday":    {"open": "07:00", "close": "13:00", "closed": False},
        }
    },
    "bar": {
        "label": "Bar / Pub",
        "category": "food",
        "notes": "Closing times depend heavily on local licensing laws.",
        "hours": {
            "monday":    {"open": "16:00", "close": "00:00", "closed": False},
            "tuesday":   {"open": "16:00", "close": "00:00", "closed": False},
            "wednesday": {"open": "16:00", "close": "00:00", "closed": False},
            "thursday":  {"open": "16:00", "close": "01:00", "closed": False},
            "friday":    {"open": "15:00", "close": "02:00", "closed": False},
            "saturday":  {"open": "12:00", "close": "02:00", "closed": False},
            "sunday":    {"open": "12:00", "close": "23:00", "closed": False},
        }
    },

    # ─── FINANCE ─────────────────────────────────────────────────────
    "bank": {
        "label": "Bank",
        "category": "finance",
        "notes": "Banks are typically closed on public holidays.",
        "hours": {
            "monday":    {"open": "09:00", "close": "17:00", "closed": False},
            "tuesday":   {"open": "09:00", "close": "17:00", "closed": False},
            "wednesday": {"open": "09:00", "close": "17:00", "closed": False},
            "thursday":  {"open": "09:00", "close": "17:00", "closed": False},
            "friday":    {"open": "09:00", "close": "17:00", "closed": False},
            "saturday":  {"open": "09:00", "close": "13:00", "closed": False},
            "sunday":    {"open": None,    "close": None,    "closed": True},
        },
        "hours_by_country": {
            "UK": {
                "monday":    {"open": "09:00", "close": "16:30", "closed": False},
                "tuesday":   {"open": "09:00", "close": "16:30", "closed": False},
                "wednesday": {"open": "09:00", "close": "16:30", "closed": False},
                "thursday":  {"open": "09:00", "close": "16:30", "closed": False},
                "friday":    {"open": "09:00", "close": "16:30", "closed": False},
                "saturday":  {"open": "09:00", "close": "12:00", "closed": False},
                "sunday":    {"open": None,    "close": None,    "closed": True},
            }
        }
    },
    "atm": {
        "label": "ATM",
        "category": "finance",
        "notes": "Most ATMs are available 24/7.",
        "hours": {
            "monday":    {"open": "00:00", "close": "23:59", "closed": False},
            "tuesday":   {"open": "00:00", "close": "23:59", "closed": False},
            "wednesday": {"open": "00:00", "close": "23:59", "closed": False},
            "thursday":  {"open": "00:00", "close": "23:59", "closed": False},
            "friday":    {"open": "00:00", "close": "23:59", "closed": False},
            "saturday":  {"open": "00:00", "close": "23:59", "closed": False},
            "sunday":    {"open": "00:00", "close": "23:59", "closed": False},
        }
    },

    # ─── HEALTH ──────────────────────────────────────────────────────
    "pharmacy": {
        "label": "Pharmacy",
        "category": "health",
        "notes": "24-hour pharmacies are available in most cities.",
        "hours": {
            "monday":    {"open": "09:00", "close": "19:00", "closed": False},
            "tuesday":   {"open": "09:00", "close": "19:00", "closed": False},
            "wednesday": {"open": "09:00", "close": "19:00", "closed": False},
            "thursday":  {"open": "09:00", "close": "19:00", "closed": False},
            "friday":    {"open": "09:00", "close": "19:00", "closed": False},
            "saturday":  {"open": "09:00", "close": "17:00", "closed": False},
            "sunday":    {"open": "10:00", "close": "16:00", "closed": False},
        }
    },
    "hospital": {
        "label": "Hospital / Emergency Room",
        "category": "health",
        "notes": "Emergency departments are open 24/7. Outpatient services vary.",
        "hours": {
            "monday":    {"open": "00:00", "close": "23:59", "closed": False},
            "tuesday":   {"open": "00:00", "close": "23:59", "closed": False},
            "wednesday": {"open": "00:00", "close": "23:59", "closed": False},
            "thursday":  {"open": "00:00", "close": "23:59", "closed": False},
            "friday":    {"open": "00:00", "close": "23:59", "closed": False},
            "saturday":  {"open": "00:00", "close": "23:59", "closed": False},
            "sunday":    {"open": "00:00", "close": "23:59", "closed": False},
        }
    },
    "dental_clinic": {
        "label": "Dental Clinic",
        "category": "health",
        "notes": "Many dental offices close early on Fridays.",
        "hours": {
            "monday":    {"open": "08:00", "close": "17:00", "closed": False},
            "tuesday":   {"open": "08:00", "close": "17:00", "closed": False},
            "wednesday": {"open": "08:00", "close": "17:00", "closed": False},
            "thursday":  {"open": "08:00", "close": "17:00", "closed": False},
            "friday":    {"open": "08:00", "close": "14:00", "closed": False},
            "saturday":  {"open": None,    "close": None,    "closed": True},
            "sunday":    {"open": None,    "close": None,    "closed": True},
        }
    },
    "gym": {
        "label": "Gym / Fitness Center",
        "category": "health",
        "notes": "24-hour gyms are common. These are typical staffed hours.",
        "hours": {
            "monday":    {"open": "05:00", "close": "22:00", "closed": False},
            "tuesday":   {"open": "05:00", "close": "22:00", "closed": False},
            "wednesday": {"open": "05:00", "close": "22:00", "closed": False},
            "thursday":  {"open": "05:00", "close": "22:00", "closed": False},
            "friday":    {"open": "05:00", "close": "21:00", "closed": False},
            "saturday":  {"open": "07:00", "close": "20:00", "closed": False},
            "sunday":    {"open": "08:00", "close": "18:00", "closed": False},
        }
    },

    # ─── RETAIL ──────────────────────────────────────────────────────
    "grocery_store": {
        "label": "Grocery Store / Supermarket",
        "category": "retail",
        "notes": "Many large supermarkets are open 24 hours.",
        "hours": {
            "monday":    {"open": "07:00", "close": "22:00", "closed": False},
            "tuesday":   {"open": "07:00", "close": "22:00", "closed": False},
            "wednesday": {"open": "07:00", "close": "22:00", "closed": False},
            "thursday":  {"open": "07:00", "close": "22:00", "closed": False},
            "friday":    {"open": "07:00", "close": "22:00", "closed": False},
            "saturday":  {"open": "07:00", "close": "22:00", "closed": False},
            "sunday":    {"open": "08:00", "close": "21:00", "closed": False},
        }
    },
    "department_store": {
        "label": "Department Store",
        "category": "retail",
        "notes": "Hours extend during holiday seasons.",
        "hours": {
            "monday":    {"open": "10:00", "close": "21:00", "closed": False},
            "tuesday":   {"open": "10:00", "close": "21:00", "closed": False},
            "wednesday": {"open": "10:00", "close": "21:00", "closed": False},
            "thursday":  {"open": "10:00", "close": "21:00", "closed": False},
            "friday":    {"open": "10:00", "close": "21:00", "closed": False},
            "saturday":  {"open": "10:00", "close": "21:00", "closed": False},
            "sunday":    {"open": "11:00", "close": "18:00", "closed": False},
        }
    },
    "convenience_store": {
        "label": "Convenience Store",
        "category": "retail",
        "notes": "Many convenience stores operate 24/7.",
        "hours": {
            "monday":    {"open": "06:00", "close": "23:00", "closed": False},
            "tuesday":   {"open": "06:00", "close": "23:00", "closed": False},
            "wednesday": {"open": "06:00", "close": "23:00", "closed": False},
            "thursday":  {"open": "06:00", "close": "23:00", "closed": False},
            "friday":    {"open": "06:00", "close": "23:00", "closed": False},
            "saturday":  {"open": "06:00", "close": "23:00", "closed": False},
            "sunday":    {"open": "07:00", "close": "22:00", "closed": False},
        }
    },

    # ─── SERVICES ────────────────────────────────────────────────────
    "post_office": {
        "label": "Post Office",
        "category": "services",
        "notes": "Closed on public holidays. Some locations open Saturdays only until noon.",
        "hours": {
            "monday":    {"open": "09:00", "close": "17:00", "closed": False},
            "tuesday":   {"open": "09:00", "close": "17:00", "closed": False},
            "wednesday": {"open": "09:00", "close": "17:00", "closed": False},
            "thursday":  {"open": "09:00", "close": "17:00", "closed": False},
            "friday":    {"open": "09:00", "close": "17:00", "closed": False},
            "saturday":  {"open": "09:00", "close": "12:00", "closed": False},
            "sunday":    {"open": None,    "close": None,    "closed": True},
        }
    },
    "gas_station": {
        "label": "Gas Station / Petrol Station",
        "category": "services",
        "notes": "Many gas stations are open 24/7.",
        "hours": {
            "monday":    {"open": "06:00", "close": "22:00", "closed": False},
            "tuesday":   {"open": "06:00", "close": "22:00", "closed": False},
            "wednesday": {"open": "06:00", "close": "22:00", "closed": False},
            "thursday":  {"open": "06:00", "close": "22:00", "closed": False},
            "friday":    {"open": "06:00", "close": "22:00", "closed": False},
            "saturday":  {"open": "06:00", "close": "22:00", "closed": False},
            "sunday":    {"open": "07:00", "close": "21:00", "closed": False},
        }
    },
    "laundromat": {
        "label": "Laundromat",
        "category": "services",
        "notes": "Self-service laundromats may be open 24/7.",
        "hours": {
            "monday":    {"open": "07:00", "close": "21:00", "closed": False},
            "tuesday":   {"open": "07:00", "close": "21:00", "closed": False},
            "wednesday": {"open": "07:00", "close": "21:00", "closed": False},
            "thursday":  {"open": "07:00", "close": "21:00", "closed": False},
            "friday":    {"open": "07:00", "close": "21:00", "closed": False},
            "saturday":  {"open": "07:00", "close": "21:00", "closed": False},
            "sunday":    {"open": "08:00", "close": "20:00", "closed": False},
        }
    },
    "barbershop": {
        "label": "Barbershop / Hair Salon",
        "category": "services",
        "notes": "Many barbershops are closed on Mondays.",
        "hours": {
            "monday":    {"open": None,    "close": None,    "closed": True},
            "tuesday":   {"open": "09:00", "close": "18:00", "closed": False},
            "wednesday": {"open": "09:00", "close": "18:00", "closed": False},
            "thursday":  {"open": "09:00", "close": "18:00", "closed": False},
            "friday":    {"open": "09:00", "close": "19:00", "closed": False},
            "saturday":  {"open": "08:00", "close": "17:00", "closed": False},
            "sunday":    {"open": None,    "close": None,    "closed": True},
        }
    },

    # ─── GOVERNMENT ──────────────────────────────────────────────────
    "government_office": {
        "label": "Government Office / City Hall",
        "category": "government",
        "notes": "Closed on public holidays. Some services available online 24/7.",
        "hours": {
            "monday":    {"open": "08:30", "close": "16:30", "closed": False},
            "tuesday":   {"open": "08:30", "close": "16:30", "closed": False},
            "wednesday": {"open": "08:30", "close": "16:30", "closed": False},
            "thursday":  {"open": "08:30", "close": "16:30", "closed": False},
            "friday":    {"open": "08:30", "close": "16:30", "closed": False},
            "saturday":  {"open": None,    "close": None,    "closed": True},
            "sunday":    {"open": None,    "close": None,    "closed": True},
        }
    },

    # ─── EDUCATION ───────────────────────────────────────────────────
    "school": {
        "label": "School",
        "category": "education",
        "notes": "Hours are during term time only. Closed on school holidays.",
        "hours": {
            "monday":    {"open": "08:00", "close": "15:30", "closed": False},
            "tuesday":   {"open": "08:00", "close": "15:30", "closed": False},
            "wednesday": {"open": "08:00", "close": "15:30", "closed": False},
            "thursday":  {"open": "08:00", "close": "15:30", "closed": False},
            "friday":    {"open": "08:00", "close": "15:30", "closed": False},
            "saturday":  {"open": None,    "close": None,    "closed": True},
            "sunday":    {"open": None,    "close": None,    "closed": True},
        }
    },
    "library": {
        "label": "Public Library",
        "category": "education",
        "notes": "Hours vary by branch. Many reduce hours on Sundays.",
        "hours": {
            "monday":    {"open": "09:00", "close": "20:00", "closed": False},
            "tuesday":   {"open": "09:00", "close": "20:00", "closed": False},
            "wednesday": {"open": "09:00", "close": "20:00", "closed": False},
            "thursday":  {"open": "09:00", "close": "20:00", "closed": False},
            "friday":    {"open": "09:00", "close": "18:00", "closed": False},
            "saturday":  {"open": "10:00", "close": "17:00", "closed": False},
            "sunday":    {"open": "12:00", "close": "17:00", "closed": False},
        }
    },

    # ─── ENTERTAINMENT ───────────────────────────────────────────────
    "cinema": {
        "label": "Cinema / Movie Theater",
        "category": "entertainment",
        "notes": "First showing usually at noon; last showing varies by film length.",
        "hours": {
            "monday":    {"open": "12:00", "close": "23:00", "closed": False},
            "tuesday":   {"open": "12:00", "close": "23:00", "closed": False},
            "wednesday": {"open": "12:00", "close": "23:00", "closed": False},
            "thursday":  {"open": "12:00", "close": "23:00", "closed": False},
            "friday":    {"open": "12:00", "close": "00:00", "closed": False},
            "saturday":  {"open": "10:00", "close": "00:00", "closed": False},
            "sunday":    {"open": "10:00", "close": "22:00", "closed": False},
        }
    },
    "museum": {
        "label": "Museum / Art Gallery",
        "category": "entertainment",
        "notes": "Many museums are closed on Mondays.",
        "hours": {
            "monday":    {"open": None,    "close": None,    "closed": True},
            "tuesday":   {"open": "10:00", "close": "17:00", "closed": False},
            "wednesday": {"open": "10:00", "close": "17:00", "closed": False},
            "thursday":  {"open": "10:00", "close": "20:00", "closed": False},
            "friday":    {"open": "10:00", "close": "17:00", "closed": False},
            "saturday":  {"open": "10:00", "close": "17:00", "closed": False},
            "sunday":    {"open": "11:00", "close": "16:00", "closed": False},
        }
    },
}
