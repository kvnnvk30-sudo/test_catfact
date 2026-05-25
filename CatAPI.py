import pytest



class catapi():
    def __init__(self,client):
        self.client=client



    def get_fact(self,url):
        url_open = f"{self.client.url}/fact"
        self.response = self.client.get(url_open)
        assert self.response.status_code == 200
        assert "fact" in self.response.json()
        assert ((self.response.json()["fact"]) == str(self.response.json()["fact"]))

    def get_facts_list1(self):
        url_open = f"{self.client.url}/facts?limit=5"
        response =self.client.get(url_open)
        assert response.status_code == 200
        self.response_data =response.json()
        assert "data" in self.response_data
        self.fact_list = self.response_data["data"]
        # 5=(2*(500/400)+(52-2)/20)
        assert len(self.fact_list) == 2 * (500 / 400) + (52 - 2) / 20


    def fact_length(self):
        url_open = f"{self.client.url}/fact"
        self.response = self.client.get(url_open)
        assert self.response.status_code == 200
        self.data = self.response.json()
        self.response_data = self.response.json()
        fact_text =self.response_data["fact"]
        assert self.data["length"] == len(self.data["fact"])
        assert len(fact_text) == 100, (f"\nтут найден Баг"
                                       f"\n'assert len(fact_text)==100'"
                                       f"\n он динамичный может быть больше или меньше")