async function fetchProducts() {
    const res = await fetch('https://fakestoreapi.com/products');
    return res.ok ? res.json() : [];
}

function renderProducts(products) {
    const list = document.getElementById('productList');
    list.innerHTML = '';
    if (products.length === 0) {
        list.innerHTML = '<p>No products found.</p>';
        return;
    }
    products.forEach(p => {
        const div = document.createElement('div');
        div.className = 'product';
        div.innerHTML = `
            <img src="${p.image}" alt="${p.title}">
            <div class="product-title">${p.title}</div>
            <div class="product-price">$${p.price}</div>
            <div class="product-rating">Rating: ${p.rating?.rate ?? 'N/A'} (${p.rating?.count ?? 0} reviews)</div>
        `;
        div.style.cursor = 'pointer';
        div.onclick = () => {
            window.location.href = `detail.html?id=${p.id}`;
        };
        list.appendChild(div);
    });
}

function applyFilters() {
    const minPrice = parseFloat(document.getElementById('minPrice').value) || 0;
    const maxPrice = parseFloat(document.getElementById('maxPrice').value) || 1e9;
    const minRating = parseFloat(document.getElementById('minRating').value) || 0;
    fetchProducts().then(products => {
        const filtered = products.filter(p =>
            p.price >= minPrice &&
            p.price <= maxPrice &&
            (p.rating?.rate ?? 0) >= minRating
        );
        renderProducts(filtered);
    });
}

document.addEventListener('DOMContentLoaded', () => {
    fetchProducts().then(renderProducts);
});
