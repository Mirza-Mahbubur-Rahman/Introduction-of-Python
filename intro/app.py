# This is a comment (like // in JavaScript)

# 1. Variables and basic printing
user_name = "Developer"
print(f"Hello, {user_name}! Welcome to Python.")  # This f"" is like JS template literals ``

# 2. A simple list (Array) and loop
skills = ["JavaScript", "React", "Next.js", "Python"]

print("\nLooping through your skills:")
for skill in skills:
    print(f" - Code with {skill}")

# 3. A simple conditional
if "Python" in skills:
    print("\nEnvironment setup complete! Ready to build.")


    # A list of dictionaries (like an array of objects in JS)
courses = [
    {"title": "React Basics", "is_free": True},
    {"title": "Next.js Advanced", "is_free": False},
    {"title": "Python for JS Devs", "is_free": True},
]

# 1. Map: Extract just the titles (like courses.map(c => c.title))
all_titles = [course["title"] for course in courses]
print("All Courses:", all_titles)

# 2. Filter: Get only the free courses (like courses.filter(c => c.is_free))
free_courses = [course for course in courses if course["is_free"]]
print("Free Courses:", free_courses)           