from db import db


class Producto(db.Model):
    __tablename__ = "productos"
    __table_args__ = (
    db.CheckConstraint("precio >= 0", name="ck_producto_precio"),
    db.CheckConstraint("stock >= 0", name="ck_producto_stock"),
)

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False)
    codigo = db.Column(db.String(50), unique=True, nullable=False)
    descripcion = db.Column(db.String(500), nullable=True)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    imagen_url = db.Column(db.String(500), nullable=True)

    categoria_id = db.Column(
        db.Integer,
        db.ForeignKey("categorias.id"),
        nullable=False
    )

    proveedor_id = db.Column(
        db.Integer,
        db.ForeignKey("proveedores.id"),
        nullable=False
    )

    categoria = db.relationship("Categoria", backref="productos")
    proveedor = db.relationship("Proveedor", backref="productos")