import os
from flask import Flask, render_template, abort

app = Flask(__name__)

# Mock database of stories
POSTS = {
    "what-growing-up-taught-me": {
        "title": "What Growing Up Taught Me",
        "slug": "what-growing-up-taught-me",
        "category": "Growth",
        "date": "June 15, 2026",
        "read_time": "5 min read",
        "cover_image": "/static/images/cover_growing_up.jpg",
        "excerpt": "A reflection on how time speeds up, how priorities shift, and the beauty of embracing the unknown as we age.",
        "content": [
            "We spend our childhood rushing to grow up, imagining the freedom of adulthood. But as the years accumulate, you realize that growing up isn't about reaching some final destination. It’s a continuous unfolding of self-discovery, filled with lessons you never saw coming.",
            "The first major realization is that time changes its pace. In youth, a summer feels like an epoch. In adulthood, years slip through your fingers like sand. This realization forces a shift in perspective: if time is accelerating, then the present moment is the only currency that truly matters. Learning to slow down and notice the details becomes an act of rebellion and survival.",
            "Secondly, our relationship with uncertainty changes. When we are young, we expect to have everything figured out by a certain age. Growing up teaches you the liberating truth that nobody has it fully figured out. We are all improvising, adapting, and navigating our way through the dark. Embracing this uncertainty removes the heavy burden of perfection.",
            "Finally, the definition of success shifts. It moves away from external validation—titles, acquisitions, and status—towards internal peace, meaningful connections, and the freedom to spend your days authentically. Growing up is, ultimately, a process of shedding what you thought you needed to become who you actually are."
        ],
        "featured": True
    },
    "lessons-from-failure": {
        "title": "Lessons From Failure",
        "slug": "lessons-from-failure",
        "category": "Lessons",
        "date": "May 28, 2026",
        "read_time": "6 min read",
        "cover_image": "/static/images/cover_failure.jpg",
        "excerpt": "Analyzing a major personal setback and how it redirected me to a better path, teaching the value of resilience over perfection.",
        "content": [
            "We live in a culture that highlights victories and hides defeats. We scroll through feeds of endless achievements, creating a false standard of linear progress. But the moments that truly shape us are rarely our triumphs; they are our failures.",
            "A few years ago, I poured my heart, savings, and time into a venture that I was certain would succeed. When it collapsed, the shame was paralyzing. I felt like I had let down everyone who believed in me, and worse, I had let down myself. It took months to shake off the dust and look at the wreckage objectively.",
            "What I found in that wreckage was a series of invaluable lessons. Failure is a ruthless mirror. It shows you exactly where your blind spots were, where your ego drove decisions instead of logic, and where you ignored your intuition. It strip-mines away pretension, leaving you with raw, unfiltered reality.",
            "More than that, it builds resilience. Once you survive a failure you thought would break you, you lose your fear of it. You realize that failure is not an identity—it is simply an event. It is a redirection, a signpost telling you that this particular path was not yours to walk, clearing the way for a more authentic journey."
        ],
        "featured": True
    },
    "small-moments-that-matter": {
        "title": "Small Moments That Matter",
        "slug": "small-moments-that-matter",
        "category": "Inspiration",
        "date": "April 12, 2026",
        "read_time": "4 min read",
        "cover_image": "/static/images/cover_small_moments.jpg",
        "excerpt": "A tribute to the small, quiet moments—like morning coffee or an unexpected conversation—that often shape us more than major milestones.",
        "content": [
            "If you ask someone to tell you their life story, they will usually give you a list of peaks and valleys: graduations, new jobs, marriages, losses, and moves. We organize our memories around these major milestones, treating them as the chapters of our lives.",
            "But if you examine the actual texture of daily existence, life isn't lived in the milestones. It is lived in the transitions, the quiet spaces between the events. It is lived in the small moments that we so often take for granted.",
            "Think of the early morning light filtering through the kitchen window as your coffee brews. The sound of rain on a tin roof while you're wrapped in a blanket. An unexpected, deep conversation with a old friend that lasts until midnight. A smile shared with a stranger on a crowded train.",
            "These moments are quiet, but they are not insignificant. They are the threads that weave the fabric of our days. When we practice mindfulness and train ourselves to notice and savor these moments, we realize that happiness isn't a distant goal to be achieved—it is a continuous current flowing beneath the noise of our busy lives."
        ],
        "featured": True
    },
    "the-day-everything-changed": {
        "title": "The Day Everything Changed",
        "slug": "the-day-everything-changed",
        "category": "Memories",
        "date": "March 05, 2026",
        "read_time": "7 min read",
        "cover_image": "/static/images/cover_everything_changed.jpg",
        "excerpt": "A turning point story about stepping out of the comfort zone, moving to a new place, and making a bold decision that redefined my life path.",
        "content": [
            "There are days that pass without notice, and then there are days that stand as clean dividers in our history. The before and the after. For me, that day came when I decided to pack two suitcases, leave the only city I had ever known, and move across the country to start over.",
            "It wasn't a choice born out of desperation, but rather a quiet, persistent realization that if I stayed in my comfort zone, my life would remain entirely predictable. Safety is a comfortable cocoon, but nothing grows there. The day of the flight, sitting in the terminal watching the planes take off, my heart was hammering with a mixture of terror and exhilaration.",
            "Stepping off the plane into a city where I knew absolutely no one was a shock to the system. The familiar landmarks were gone; the safety net was dissolved. Every daily task, from finding a grocery store to riding public transit, required conscious effort. It was exhausting, but it was also incredibly activating.",
            "That decision taught me that change is the ultimate catalyst for growth. When you strip away the external structures that define you, you are forced to discover who you are without them. The day everything changed was the day I realized that I had the agency to write my own story, and that fear is often just excitement in a different outfit."
        ],
        "featured": False
    },
    "a-journey-ill-never-forget": {
        "title": "A Journey I'll Never Forget",
        "slug": "a-journey-ill-never-forget",
        "category": "Travel",
        "date": "January 20, 2026",
        "read_time": "8 min read",
        "cover_image": "/static/images/cover_journey.jpg",
        "excerpt": "A travel story about a solo hike through rugged mountains that expanded my horizons and changed how I see my place in the world.",
        "content": [
            "Travel has a unique way of resetting our internal compass. But some journeys go deeper than others, altering not just our location, but our perspective. My trek through the high peaks of the Andes was one of those journeys.",
            "Hiking solo for five days with nothing but a backpack and a map, I was stripped of the constant digital connectivity that characterizes modern life. There were no notifications, no emails, and no deadlines. The only goals were to walk, eat, and find shelter before sunset.",
            "The physical challenge was immense. The altitude made every breath a conscious effort, and the steep, rocky trails tested my endurance. Yet, as I stood at the pass of Salkantay, 15,000 feet above sea level, surrounded by towering, snow-capped giants, all the exhaustion evaporated. I felt incredibly small, yet profoundly connected to the ancient rhythm of the earth.",
            "That journey taught me the power of solitude and simplicity. In the silence of the mountains, the noise of daily anxieties faded away, replaced by a deep clarity. I realized that the best journeys are the ones that lead you inward, showing you that the strength you were searching for outside was already within you all along."
        ],
        "featured": False
    }
}

@app.route("/")
def index():
    # Get featured posts
    featured = [post for post in POSTS.values() if post["featured"]]
    return render_template("index.html", posts=featured)

@app.route("/stories")
def stories():
    return render_template("stories.html", posts=list(POSTS.values()))

@app.route("/stories/<slug>")
def post(slug):
    post_data = POSTS.get(slug)
    if not post_data:
        abort(404)
    # Get related posts (exclude current, take up to 2)
    related = [p for p in POSTS.values() if p["slug"] != slug][:2]
    return render_template("post.html", post=post_data, related=related)

@app.route("/about")
def about():
    return render_template("about.html")

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    # Check if debug mode is explicitly set in environment
    if os.environ.get('FLASK_ENV') == 'development' or os.environ.get('FLASK_DEBUG') == '1':
        app.run(debug=True)
    else:
        try:
            from waitress import serve
            print("Starting Waitress production WSGI server on http://0.0.0.0:8000...")
            serve(app, host="0.0.0.0", port=8000)
        except ImportError:
            print("Waitress WSGI server not found. Falling back to Flask dev server...")
            print("Run 'pip install waitress' to use production WSGI serving locally.")
            app.run(debug=True)

