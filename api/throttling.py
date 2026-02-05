from rest_framework.throttling import UserRateThrottle, AnonRateThrottle

class JackrateThrottle(UserRateThrottle):
    rate = '10/hour'