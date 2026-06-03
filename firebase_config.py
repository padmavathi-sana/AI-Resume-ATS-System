import pyrebase

firebase_config = {
    "apiKey": "AIzaSyDwDM1XFZVpapgSs5yrpT9tmaDmPri0hs0",
    "authDomain": "ai-resume-ats-system.firebaseapp.com",
    "projectId": "ai-resume-ats-system",
    "storageBucket": "ai-resume-ats-system.appspot.com",

    # ✅ REQUIRED (even if empty project)
    "databaseURL": ""
}

firebase = pyrebase.initialize_app(firebase_config)
auth = firebase.auth()