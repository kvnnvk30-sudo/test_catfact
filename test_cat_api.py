from dist.test.CATT.CatAPI import *


def test_get_fact(client):
    cat=catapi(client)
    cat.get_fact(None)




def test_get_facts_list(client):
    cat = catapi(client)
    cat.get_facts_list1()


def test_fact_length(client):
    cat = catapi(client)
    cat.get_fact(None)