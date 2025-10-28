const nav = document.querySelector('nav');

document.addEventListener("scroll", () => {
  const scrollTop = window.scrollY;

  if (scrollTop > window.innerHeight) {
    nav.classList.add('invisible');
  } else if (scrollTop > 100) {
    nav.classList.add('bg-gray-900');
    nav.classList.remove('invisible');
  } else {
    nav.classList.remove('bg-gray-900');
    nav.classList.remove('invisible');
  }
});