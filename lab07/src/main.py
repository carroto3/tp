from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from models import Base, Category, Product


def createCategory(session, name):
    category = Category(name=name)
    session.add(category)
    session.commit()
    return category


def createProduct(session, name, price, categoryId):
    product = Product(name=name, price=price, category_id=categoryId)
    session.add(product)
    session.commit()
    return product


def getProductsByCategory(session, categoryId):
    return session.query(Product).filter_by(category_id=categoryId).all()


def moveProductToCategory(session, productId, categoryId):
    product = session.get(Product, productId)
    product.category_id = categoryId
    session.commit()


def deleteCategory(session, categoryId):
    category = session.get(Category, categoryId)
    session.delete(category)
    session.commit()


def main():
    # по умолчанию sqlite в памяти, чтобы пример запускался без установленного postgres
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        electronics = createCategory(session, "Электроника")
        books = createCategory(session, "Книги")
        electronicsId = electronics.id
        booksId = books.id

        createProduct(session, "Ноутбук", 1200.00, electronicsId)
        createProduct(session, "Смартфон", 800.00, electronicsId)
        novel = createProduct(session, "Роман", 25.50, booksId)
        createProduct(session, "Сборник стихов", 15.00, booksId)

        print("Продукты в категории «Книги»:")
        for product in getProductsByCategory(session, booksId):
            print(f"  {product.name} - {product.price:.2f}")

        moveProductToCategory(session, novel.id, electronicsId)
        print("\nПосле переноса романа в «Электронику»:")
        for product in getProductsByCategory(session, electronicsId):
            print(f"  {product.name} - {product.price:.2f}")

        deleteCategory(session, booksId)
        print("\nПосле удаления категории «Книги»:")
        print("  продуктов в категории:", len(getProductsByCategory(session, booksId)))
        print("  всего продуктов:", session.query(Product).count())


if __name__ == "__main__":
    main()
