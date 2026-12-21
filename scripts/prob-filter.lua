-- Pandoc Lua filter for 2026-eng-prob-stat
-- Converts VuePress-style containers, proof blockquotes, SVG figure links,
-- Appendix tables, and zero-intrusion <!-- latex: ... --> layout directives
-- into clean ctexart LaTeX matching our hand-tuned typography.

local DEFAULT_FIG_WIDTH = "0.60"

-- Convert HTML <br> / <br/> tags (used inside Markdown tables) to LaTeX \newline{}
local function replace_br_in_inlines(inlines)
  return pandoc.walk_block(pandoc.Plain(inlines), {
    RawInline = function(el)
      if el.format == "html" and el.text:match("^%s*<br%s*/?>%s*$") then
        return pandoc.RawInline("latex", "\\newline{}")
      end
    end
  }).content
end

function RawInline(el)
  if el.format == "html" and el.text:match("^%s*<br%s*/?>%s*$") then
    return pandoc.RawInline("latex", "\\newline{}")
  end
end

-- Parse Markdown string into LaTeX fragment (for container titles)
local function md_inline_to_latex(md_text)
  if not md_text or md_text == "" then
    return ""
  end
  local doc = pandoc.read(md_text, "markdown+tex_math_dollars-smart")
  local tex = pandoc.write(doc, "latex")
  return (tex:gsub("^%s+", ""):gsub("%s+$", ""))
end

-- Convert math-containing heading inlines to readable Unicode PDF bookmark string
local function math_to_unicode(s)
  local reps = {
    { "\\Gamma", "Γ" },
    { "\\Delta", "Δ" },
    { "\\Theta", "Θ" },
    { "\\Lambda", "Λ" },
    { "\\Pi", "Π" },
    { "\\Sigma", "Σ" },
    { "\\Phi", "Φ" },
    { "\\varPhi", "Φ" },
    { "\\Psi", "Ψ" },
    { "\\Omega", "Ω" },
    { "\\alpha", "α" },
    { "\\beta", "β" },
    { "\\gamma", "γ" },
    { "\\delta", "δ" },
    { "\\varepsilon", "ε" },
    { "\\epsilon", "ε" },
    { "\\lambda", "λ" },
    { "\\mu", "μ" },
    { "\\nu", "ν" },
    { "\\pi", "π" },
    { "\\rho", "ρ" },
    { "\\sigma", "σ" },
    { "\\tau", "τ" },
    { "\\phi", "φ" },
    { "\\varphi", "φ" },
    { "\\chi", "χ" },
    { "\\omega", "ω" },
    { "%^2", "²" },
    { "%^3", "³" },
  }
  local out = s
  -- Convert \frac{a}{b} or \dfrac{a}{b} -> a/b
  out = out:gsub("\\d?frac%s*(%b{})%s*(%b{})", function(a, b)
    return a:sub(2, -2) .. "/" .. b:sub(2, -2)
  end)
  for _, pair in ipairs(reps) do
    out = out:gsub(pair[1], pair[2])
  end
  out = out:gsub("[{}]", "")
  out = out:gsub("\\[,;! ]", " ")
  return out
end

local function inlines_to_bookmark(inlines)
  local parts = {}
  for _, el in ipairs(inlines) do
    if el.t == "Math" then
      table.insert(parts, math_to_unicode(el.text))
    elseif el.t == "Str" then
      table.insert(parts, el.text)
    elseif el.t == "Space" or el.t == "SoftBreak" then
      table.insert(parts, " ")
    elseif el.t == "Code" then
      table.insert(parts, el.text)
    elseif el.content then
      table.insert(parts, inlines_to_bookmark(el.content))
    end
  end
  return (table.concat(parts):gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", ""))
end

local function has_math(inlines)
  for _, el in ipairs(inlines) do
    if el.t == "Math" then
      return true
    elseif el.content and has_math(el.content) then
      return true
    end
  end
  return false
end

local function render_header(hdr, custom_bookmark)
  local cmds = { "section", "subsection", "subsubsection", "paragraph", "subparagraph" }
  local cmd = cmds[hdr.level] or "paragraph"
  local display_tex = pandoc.write(pandoc.Pandoc({ pandoc.Plain(hdr.content) }), "latex")
  display_tex = (display_tex:gsub("^%s+", ""):gsub("%s+$", ""))

  local title_arg
  if custom_bookmark then
    title_arg = string.format("\\texorpdfstring{%s}{%s}", display_tex, custom_bookmark)
  elseif has_math(hdr.content) then
    local bm = inlines_to_bookmark(hdr.content)
    title_arg = string.format("\\texorpdfstring{%s}{%s}", display_tex, bm)
  else
    title_arg = display_tex
  end

  local label = ""
  if hdr.identifier and hdr.identifier ~= "" then
    label = string.format("\\label{%s}", hdr.identifier)
  end
  return pandoc.RawBlock("latex", string.format("\\%s{%s}%s", cmd, title_arg, label))
end

-- Map Markdown figure path (./figures/foo.svg) -> figures/pdf/foo.pdf
local function figure_src_to_pdf(src)
  local name = src:match("([^/]+)$") or src
  name = name:gsub("%.svg$", ".pdf")
  return "figures/pdf/" .. name
end

local function render_centered_image(img, width)
  local w = width or DEFAULT_FIG_WIDTH
  local pdf_path = figure_src_to_pdf(img.src)
  local tex = string.format(
    "\\begin{center}\n\\includegraphics[width=%s\\linewidth]{%s}\n\\end{center}",
    w, pdf_path
  )
  return pandoc.RawBlock("latex", tex)
end

-- Render a Pandoc Table cell's blocks to inline LaTeX string
local function render_cell_latex(blocks)
  local pieces = {}
  for _, blk in ipairs(blocks) do
    local walked = pandoc.walk_block(blk, {
      RawInline = function(el)
        if el.format == "html" and el.text:match("^%s*<br%s*/?>%s*$") then
          return pandoc.RawInline("latex", "\\newline{}")
        end
      end
    })
    local tex = pandoc.write(pandoc.Pandoc({ walked }), "latex")
    tex = (tex:gsub("^%s+", ""):gsub("%s+$", ""))
    if tex ~= "" then
      table.insert(pieces, tex)
    end
  end
  return table.concat(pieces, "\\newline{}")
end

-- Render a Table block into clean booktabs longtable with optional custom widths and nobreak rows
local function render_table(tbl, opts)
  local ncols = #tbl.colspecs
  local widths = {}
  if opts.cols and #opts.cols == ncols then
    widths = opts.cols
  else
    local each = string.format("%.3f", 0.95 / ncols)
    for i = 1, ncols do
      widths[i] = each
    end
  end

  local nobreak = opts.nobreak_rows or {}

  local lines = {}
  table.insert(lines, "\\begin{longtable}{@{}")
  for i = 1, ncols do
    local suffix = (i == ncols) and "@{}}" or ""
    table.insert(lines, string.format("  >{\\raggedright\\arraybackslash}p{%s\\linewidth}%s", widths[i], suffix))
  end
  table.insert(lines, "\\toprule")

  -- Header rows
  if tbl.head and tbl.head.rows then
    for _, row in ipairs(tbl.head.rows) do
      local cells = {}
      for _, cell in ipairs(row.cells) do
        local content = render_cell_latex(cell.contents)
        table.insert(cells, string.format("\\textbf{%s}", content))
      end
      table.insert(lines, table.concat(cells, " & ") .. " \\\\")
    end
  end

  table.insert(lines, "\\midrule")
  table.insert(lines, "\\endhead")
  table.insert(lines, "\\bottomrule")
  table.insert(lines, "\\endlastfoot")

  -- Body rows
  local row_idx = 0
  for _, body in ipairs(tbl.bodies) do
    for _, row in ipairs(body.body) do
      row_idx = row_idx + 1
      local cells = {}
      for _, cell in ipairs(row.cells) do
        table.insert(cells, render_cell_latex(cell.contents))
      end
      local ending = nobreak[row_idx] and " \\\\*" or " \\\\"
      table.insert(lines, table.concat(cells, " & ") .. ending)
    end
  end

  table.insert(lines, "\\end{longtable}")
  return pandoc.RawBlock("latex", table.concat(lines, "\n"))
end

-- Parse <!-- latex: ... --> directive comment
local function parse_latex_directive(text)
  local body = text:match("^%s*<!%-%-%s*latex:%s*(.-)%s*%-%->%s*$")
  if not body then
    return nil
  end
  local dir = {}
  if body == "clearpage" then
    dir.clearpage = true
    return dir
  end
  local bookmark = body:match("^bookmark=(.+)$")
  if bookmark then
    dir.bookmark = (bookmark:gsub("^%s+", ""):gsub("%s+$", ""))
    return dir
  end
  for key, val in body:gmatch("([%w%-]+)=([^%s]+)") do
    if key == "width" then
      dir.width = val
    elseif key == "cols" then
      local cols = {}
      for num in val:gmatch("[^,]+") do
        table.insert(cols, num)
      end
      dir.cols = cols
    elseif key == "nobreak-rows" then
      local set = {}
      for num in val:gmatch("[^,]+") do
        local n = tonumber(num)
        if n then set[n] = true end
      end
      dir.nobreak_rows = set
    end
  end
  return dir
end

-- Check whether a block is a standalone image (Figure or Para with a single Image)
local function extract_standalone_image(blk)
  if blk.t == "Figure" then
    for _, sub in ipairs(blk.content) do
      if (sub.t == "Plain" or sub.t == "Para") and #sub.content == 1 and sub.content[1].t == "Image" then
        return sub.content[1]
      end
    end
  elseif blk.t == "Para" and #blk.content == 1 and blk.content[1].t == "Image" then
    return blk.content[1]
  end
  return nil
end

-- Process block lists so directives attach cleanly to the immediately following block
function Blocks(blocks)
  local out = {}
  local pending = {}

  for _, blk in ipairs(blocks) do
    if blk.t == "RawBlock" and blk.format == "html" then
      local dir = parse_latex_directive(blk.text)
      if dir then
        if dir.clearpage then
          table.insert(out, pandoc.RawBlock("latex", "\\clearpage"))
        else
          for k, v in pairs(dir) do
            pending[k] = v
          end
        end
      elseif blk.text:match("^%s*<!%-%-.*%-%->%s*$") then
        -- Drop other HTML comments silently
      else
        table.insert(out, blk)
      end
    elseif blk.t == "Header" then
      table.insert(out, render_header(blk, pending.bookmark))
      pending = {}
    elseif blk.t == "Table" then
      table.insert(out, render_table(blk, pending))
      pending = {}
    elseif extract_standalone_image(blk) then
      local img = extract_standalone_image(blk)
      table.insert(out, render_centered_image(img, pending.width))
      pending = {}
    elseif blk.t == "BlockQuote" then
      table.insert(out, pandoc.RawBlock("latex", "\\begin{attachedproof}"))
      for _, inner in ipairs(blk.content) do
        table.insert(out, inner)
      end
      table.insert(out, pandoc.RawBlock("latex", "\\end{attachedproof}"))
      pending = {}
    elseif blk.t == "Div" and (blk.classes:includes("importantnote") or blk.classes:includes("examplenote")) then
      local env = blk.classes:includes("importantnote") and "importantnote" or "examplenote"
      local title_tex = md_inline_to_latex(blk.attributes["data-title"] or "")
      table.insert(out, pandoc.RawBlock("latex", string.format("\\begin{%s}{%s}", env, title_tex)))
      for _, inner in ipairs(blk.content) do
        table.insert(out, inner)
      end
      table.insert(out, pandoc.RawBlock("latex", string.format("\\end{%s}", env)))
      pending = {}
    else
      table.insert(out, blk)
      pending = {}
    end
  end

  return out
end
