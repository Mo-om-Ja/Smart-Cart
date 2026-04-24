from products import ProductDB

db = ProductDB()

print(db.get_product("123456"))
print(db.get_product("999888"))
print(db.get_product("000000"))
