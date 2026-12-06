function applyPreference(key, value) {
	document.documentElement.setAttribute('data-' + key, value);
	const example = document.querySelector('[data-example="set-' + key + '"] [data-token="string"]');
	if (example) example.textContent = '"' + value + '"';
}

document.addEventListener('click', event => {
	const button = event.target.closest('.color-picker button[data-color]');
	if (!button) return;
	const color = button.dataset.color;
	applyPreference('color', color);
	storage.action('save', 'color', color);
});

document.addEventListener('change', event => {
	if (!event.target.matches('.theme-picker [name="dark_mode"]')) return;
	const theme = event.target.checked ? 'dark' : 'light';
	applyPreference('theme', theme);
	storage.action('save', 'theme', theme);
});
