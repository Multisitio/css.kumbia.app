const color = storage.action('read', 'color') || 'green';
const theme = storage.action('read', 'theme') || 'dark';
applyPreference('color', color);
applyPreference('theme', theme);

const darkModeSwitch = document.querySelector('.theme-picker [name="dark_mode"]');
if (darkModeSwitch) darkModeSwitch.checked = theme === 'dark';
