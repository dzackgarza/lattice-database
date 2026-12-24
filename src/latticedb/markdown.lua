-- Read a JSON array of Markdown texts and write the JSON array of their HTML, in one process.
-- Each text is converted as `pandoc --from=markdown --to=html --mathjax` converts it. Run it with
-- `pandoc lua` (https://pandoc.org/lua-filters.html#module-pandoc).
local texts = pandoc.json.decode(io.read("a"), false)
local options = pandoc.WriterOptions({ html_math_method = "mathjax" })
local pages = {}
for index, text in ipairs(texts) do
  pages[index] = pandoc.write(pandoc.read(text, "markdown"), "html", options) .. "\n"
end
io.write(pandoc.json.encode(pages))
