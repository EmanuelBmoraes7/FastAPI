from abc import ABC,abstractmethod

class UserFinderInterface:

    async def find_user_by_name(self,user_name:str) -> dict: pass