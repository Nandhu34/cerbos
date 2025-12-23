import   requests


CERBOS_URL = "http://localhost:3592/api/check/resources"



def  cerbos_client(principal, resource, action):

    payload= {
        "principal":principal,
        "resources":[
            {
                "resource":resource,
                "actions":action
            }
        ]
    }
    result =  requests.post(CERBOS_URL,json=payload,timeout=3)
    response_json= result.json()
    print(response_json)

principal={
    "id":"1",
    "roles":["public_user"],
    "attr":
    {
        "id":"1"
    }
}


resource={
    "id":"1",
    # "kind":"document",
    "kind":"route",
    "attr":{
        "id":"1"
    }
}

action =["delete"]


cerbos_client(principal=principal,  resource=resource,action=action)