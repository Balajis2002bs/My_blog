from datetime import date

from django.shortcuts import render

# Create your views here.
all_posts =[
    {
        "slug": "mountain-hiking",
        "image": "mountains.jpg",
        "title": "Mountain Hiking Adventures",
        "author": "Balaji",
        "date": date(2026,8,3),
        "excerpt": "Join me on a thrilling journey through the mountains as I share my hiking experiences, tips, and breathtaking views.",      
        "content": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed euismod, nunc ut laoreet tincidunt, nunc nisl aliquam nunc, eget aliquam nisl nunc vel nisl. Sed euismod, nunc ut laoreet tincidunt, nunc nisl aliquam nunc, eget aliquam nisl nunc vel nisl."
    },
    {
        "slug": "city-exploration",
        "image": "ccity_expo.webp",
        "title": "City Exploration Guide",
        "author": "Balaji",
        "date": date(2026,8,7),
        "excerpt": "Discover the hidden gems and vibrant culture of urban environments with my city exploration tips.",      
        "content": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed euismod, nunc ut laoreet tincidunt, nunc nisl aliquam nunc, eget aliquam nisl nunc vel nisl. Sed euismod, nunc ut laoreet tincidunt, nunc nisl aliquam nunc, eget aliquam nisl nunc vel nisl."
    },
    {
        "slug": "programming is fun",
        "image": "programming-fun.jpg", 
        "title": "Programming is Fun",
        "author": "Balaji",
        "date": date(2026,8,10),
        "excerpt": "Dive into the world of coding and discover why programming can be an enjoyable and rewarding experience.",
        "content": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed euismod, nunc ut laoreet tincidunt, nunc nisl aliquam nunc, eget aliquam nisl nunc vel nisl. Sed euismod, nunc ut laoreet tincidunt, nunc nisl aliquam nunc, eget aliquam nisl nunc vel nisl."

    }

]

def get_date(post):
    return post['date']




def index(request): 
    sorted_posts=sorted(all_posts,key=get_date)
    latest_posts=sorted_posts[-3:]


    return render(request, 'blog/index.html',{
        "posts": latest_posts
    })


def posts(request):
    return render(request, 'blog/all-posts.html',{
        "all_posts": all_posts
    })

def post_detail(request, slug):
    identified_post = next(post for post in all_posts if post["slug"] == slug)
    return render(request, 'blog/post-detail.html', {
        "post": identified_post
    })
