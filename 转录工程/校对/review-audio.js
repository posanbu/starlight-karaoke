// A local static server may ignore Range, making currentTime snap to zero.
// Buffer one album track for reliable clip seeking. Never request external media.
let latestTrack
async function prepareTrack(element, path) {
  if (element.readyState >= 1) return
  let src = path
  if (location.protocol !== 'file:') {
    if (latestTrack?.path !== path) {
      const response = await fetch(path)
      if (!response.ok) throw Error('Missing album track')
      const url = URL.createObjectURL(await response.blob())
      if (latestTrack) URL.revokeObjectURL(latestTrack.url)
      latestTrack = {path,url}
    }
    src = latestTrack.url
  }
  await new Promise((resolve,reject) => {
    element.onloadedmetadata = resolve
    element.onerror = reject
    element.preload = 'auto'
    element.src = src
  })
}
