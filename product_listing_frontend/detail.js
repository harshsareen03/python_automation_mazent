// detail.js
function getProductIdFromUrl() {
    const params = new URLSearchParams(window.location.search);
    return params.get('id');
}

async function fetchProduct(id) {
    const res = await fetch(`https://fakestoreapi.com/products/${id}`);
    return res.ok ? res.json() : null;
}

function renderProductDetail(product) {
    const container = document.getElementById('productDetail');
    if (!product) {
        container.innerHTML = '<p>Product not found.</p>';
        return;
    }
    container.innerHTML = `
        <div class="product" style="max-width:400px;margin:auto;">
            <img src="${product.image}" alt="${product.title}" style="max-width:180px;display:block;margin:auto;">
            <div class="product-title" style="margin-top:16px;">${product.title}</div>
            <div class="product-price">$${product.price}</div>
            <div class="product-rating">Rating: ${product.rating?.rate ?? 'N/A'} (${product.rating?.count ?? 0} reviews)</div>
            <div style="margin-top:12px;">${product.description}</div>
            <div style="margin-top:12px;font-size:0.95em;color:#888;">Category: ${product.category}</div>
        </div>
    `;
}

document.addEventListener('DOMContentLoaded', async () => {
    const id = getProductIdFromUrl();
    if (!id) {
        renderProductDetail(null);
        return;
    }
    const product = await fetchProduct(id);
    renderProductDetail(product);
});
