from django.shortcuts import render

FOODS = [
    {"name": "Classic Burger", "price": "₹180", "desc": "Juicy patty with fresh vegetables.", "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=700"},
    {"name": "Margherita Pizza", "price": "₹250", "desc": "Cheese, tomato and fresh basil.", "image": "https://images.unsplash.com/photo-1579751626657-72bc17010498?w=700"},
    {"name": "Pasta Alfredo", "price": "₹220", "desc": "Creamy white sauce pasta.", "image": "https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=700"},
    {"name": "Masala Dosa", "price": "₹90", "desc": "Crispy dosa with potato masala.", "image": "https://images.unsplash.com/photo-1589301760014-d929f3979?w=700"},
    {"name": "Paneer Tikka", "price": "₹190", "desc": "Grilled paneer with Indian spices.", "image": "https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=700"},
    {"name": "Veg Fried Rice", "price": "₹150", "desc": "Rice tossed with vegetables.", "image": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=700"},
    {"name": "Chicken Biryani", "price": "₹230", "desc": "Aromatic rice with traditional spices.", "image": "https://images.unsplash.com/photo-1563379091339-03246963d96c?w=700"},
    {"name": "Grilled Sandwich", "price": "₹120", "desc": "Toasted sandwich with cheese.", "image": "https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=700"},
    {"name": "French Fries", "price": "₹100", "desc": "Golden crispy potato fries.", "image": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=700"},
    {"name": "Chocolate Cake", "price": "₹130", "desc": "Rich chocolate layered cake.", "image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=700"},
    {"name": "Ice Cream", "price": "₹80", "desc": "Two scoops of creamy ice cream.", "image": "https://images.unsplash.com/photo-1501446529957-6226bd447c46?w=700"},
    {"name": "Fresh Lime Soda", "price": "₹60", "desc": "Refreshing sweet or salted soda.", "image": "https://images.unsplash.com/photo-1513558161293-cfaf765edfd4?w=700"},
]

TEAM = [
    {"name": "Arun Kumar", "role": "Restaurant Manager", "photo": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500"},
    {"name": "Priya Sharma", "role": "Head Chef", "photo": "https://images.unsplash.com/photo-1580489944761-15a19d654956?w=500"},
    {"name": "Rahul Dev", "role": "Assistant Chef", "photo": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=500"},
    {"name": "Meena Raj", "role": "HR Manager", "photo": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=500"},
    {"name": "Karthik S", "role": "Service Supervisor", "photo": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500"},
    {"name": "Divya R", "role": "Customer Relations", "photo": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=500"},
]

def home(request):
    return render(request, "home.html")

def menu(request):
    return render(request, "menu.html", {"foods": FOODS})

def administration(request):
    return render(request, "administration.html", {"team": TEAM})

def contact(request):
    return render(request, "contact.html")
