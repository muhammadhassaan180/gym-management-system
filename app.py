"""
AICT (SE-112L) - Lab 07
Task: Gym Management System website using Flask, Jinja2 templates and CSS.

Routes:
    /            -> Home page (welcome message + gym highlights)
    /about       -> About Us page (mission, team, facilities)
    /membership  -> Membership page (plans and services)
"""

from flask import Flask, render_template

app = Flask(__name__)

GYM = {
    "name": "Iron Pulse Gym",
    "tagline": "Train hard. Live strong.",
    "phone": "+92 300 1234567",
    "email": "info@ironpulse.pk",
    "address": "Shahrah-e-Faisal, Karachi",
}

MEMBER_NAME = "Hassaan"

HIGHLIGHTS = [
    {
        "icon": "🏋️",
        "title": "Modern Equipment",
        "text": "A full strength and cardio floor fitted with quality machines, free weights and functional gear.",
    },
    {
        "icon": "🧑‍🏫",
        "title": "Certified Trainers",
        "text": "Qualified coaches build safe, personal programmes for complete beginners and experienced athletes.",
    },
    {
        "icon": "🕒",
        "title": "Flexible Timings",
        "text": "Open early morning to late night, seven days a week, so training fits around your routine.",
    },
    {
        "icon": "🥗",
        "title": "Nutrition Support",
        "text": "Practical meal guidance that matches your goals, budget and everyday eating habits.",
    },
]

STATS = [
    {"value": "500+", "label": "Active members"},
    {"value": "20+", "label": "Expert trainers"},
    {"value": "10", "label": "Years of service"},
    {"value": "24/7", "label": "Member access"},
]

MISSION = (
    "Iron Pulse Gym exists to make fitness a normal, enjoyable part of everyday life. "
    "We combine professional coaching, dependable equipment and a supportive community "
    "so that every member can train with confidence — whether it is their first week "
    "or their tenth year."
)

TEAM = [
    {
        "name": "Bilal Ahmed",
        "role": "Head Coach",
        "specialty": "Strength and conditioning",
    },
    {
        "name": "Sana Khan",
        "role": "Fitness Trainer",
        "specialty": "Weight loss and mobility",
    },
    {
        "name": "Usman Tariq",
        "role": "Nutritionist",
        "specialty": "Meal planning and recovery",
    },
]

FACILITIES = [
    {
        "icon": "💪",
        "name": "Strength Zone",
        "text": "Squat racks, benches, dumbbells and cable stations for every major muscle group.",
    },
    {
        "icon": "🏃",
        "name": "Cardio Floor",
        "text": "Treadmills, cycles, rowers and cross trainers with space for interval training.",
    },
    {
        "icon": "🧘",
        "name": "Group Studio",
        "text": "A dedicated hall for yoga, aerobics and high-intensity group classes.",
    },
    {
        "icon": "🚿",
        "name": "Changing Rooms",
        "text": "Clean lockers, showers and steam facilities for a comfortable post-workout routine.",
    },
    {
        "icon": "🥤",
        "name": "Juice Bar",
        "text": "Fresh juices, protein shakes and healthy snacks available at the front desk.",
    },
    {
        "icon": "🅿️",
        "name": "Free Parking",
        "text": "Secure on-site parking for bikes and cars, with easy access from the main road.",
    },
]

PLANS = [
    {
        "name": "Basic",
        "price": "3,500",
        "features": [
            "Gym floor and cardio access",
            "Locker and shower facilities",
            "Free fitness orientation",
        ],
        "popular": False,
    },
    {
        "name": "Standard",
        "price": "5,500",
        "features": [
            "Everything in Basic",
            "Group fitness classes",
            "1 personal training session / month",
            "Basic nutrition guidance",
        ],
        "popular": True,
    },
    {
        "name": "Premium",
        "price": "8,000",
        "features": [
            "Everything in Standard",
            "4 personal training sessions / month",
            "Body composition analysis",
            "2 guest passes / month",
        ],
        "popular": False,
    },
]

SERVICES = [
    "Personal training with certified coaches",
    "Group fitness and yoga classes",
    "Nutrition counselling and meal planning",
    "Body composition and progress tracking",
    "Steam, sauna and shower facilities",
    "Locker service and free parking",
]


@app.route("/")
def home():
    """Home page: welcome message, gym highlights and quick stats."""
    return render_template(
        "index.html",
        gym=GYM,
        member_name=MEMBER_NAME,
        highlights=HIGHLIGHTS,
        stats=STATS,
    )


@app.route("/about")
def about():
    """About Us page: mission, team and facilities."""
    return render_template(
        "about.html",
        gym=GYM,
        mission=MISSION,
        team=TEAM,
        facilities=FACILITIES,
    )


@app.route("/membership")
def membership():
    """Membership page: plans and included services."""
    return render_template(
        "membership.html",
        gym=GYM,
        plans=PLANS,
        services=SERVICES,
    )


if __name__ == "__main__":
    app.run(debug=True)
