import time

class RequestTimeMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start_time = time.time()

        print("Request Method:", request.method)
        print("Request Path:", request.path)

        response = self.get_response(request)

        end_time = time.time()

        total_time = end_time - start_time

        print("Request completed in:", total_time, "seconds")

        return response