// Keep one screenshot visible even on browsers without exclusive details.
const tour = document.querySelector('.tour');
const sections = Array.from(tour.querySelectorAll('details'));
for (const section of sections) {
  section.querySelector('summary').addEventListener('click', event => {
    if (section.open) {
      event.preventDefault();
      return;
    }
    const before = section.getBoundingClientRect().top;
    for (const other of sections) other.open = false;
    // Keep the selected heading under the finger on narrow screens.
    if (window.matchMedia('(max-width: 46rem)').matches) {
      window.scrollBy({top: section.getBoundingClientRect().top - before, behavior: 'instant'});
    }
  });
}
