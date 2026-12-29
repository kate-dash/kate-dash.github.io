/* Images stay in the document flow; native full-size viewing remains available. */
for(const image of document.querySelectorAll('.screen-body img,.phone-body img,.kl-pages-overview img,.cap-pages-overview img')){
  if(image.closest('a'))continue;
  const link=document.createElement('a');
  link.className='full-pages-image-link';
  link.href=image.src;
  link.target='_blank';
  link.rel='noopener';
  link.title='Открыть изображение в полном размере';
  link.setAttribute('aria-label',(image.alt||'Макет')+' — открыть изображение в полном размере');
  image.replaceWith(link);
  link.append(image);
}
