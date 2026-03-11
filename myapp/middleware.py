class  RequestLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self,request):
        print("requested path:",request.path)

        response = self.get_response(request)

        print("Response status code:", response.status_code)
        return response