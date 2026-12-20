from fastapi import FastAPI

app=FastAPI()

#decorator ->tells us a GET route at root URL
@app.get("/")  # '/' is the endpoint of api ->address/route
def hello():  # function that runs when the route is accessed 
    return {'message': 'Hello World !'} # always take dict cuz it commmunicates and coverts directly to json format  

@app.get('/about')
def about():
    return {'manifestation' : 'Tanish Hangloo will become Billioniear in 2035 '}

# A route is a specific url path which our application reaches out to 
# each route is associated with a function (called a path operation function) that executes when that route is accessed