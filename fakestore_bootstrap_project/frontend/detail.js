async function fetchProduct(id) {
    const res = await fetch(`http://localhost:8001/api/products`);
    if (!res.ok) return null;
    const products = await res.json();
    return products.find(p => p.id == id);
}

function renderProductDetail(product) {
    const container = document.getElementById('productDetail');
    if (!product) {
        container.innerHTML = '<div class="alert alert-danger">Product not found.</div>';
        return;
    }
    container.innerHTML = `
        <div class="card mx-auto" style="max-width: 500px;">
            <img src="${product.image}" class="card-img-top p-4" alt="${product.title}" style="height:260px;object-fit:contain;">
            <div class="card-body">
                <h3 class="card-title">${product.title}</h3>
                <h5 class="card-text text-success">$${product.price}</h5>
                <p class="card-text">${product.description}</p>
                <p class="card-text text-warning">Rating: ${product.rating?.rate ?? 'N/A'} (${product.rating?.count ?? 0} reviews)</p>
                <span class="badge bg-secondary">${product.category}</span>
            </div>
        </div>
    `;
}

document.addEventListener('DOMContentLoaded', async () => {
    const params = new URLSearchParams(window.location.search);
    const id = params.get('id');
    if (!id) {
        renderProductDetail(null);
        return;
    }
    const product = await fetchProduct(id);
    renderProductDetail(product);
});
