-- pandoc filter: drop images, keep their alt text only if it carries words
function Image(el)
  local alt = pandoc.utils.stringify(el.caption or el.c[2] or {})
  if alt ~= nil and alt:match("%a%a%a") then
    return pandoc.Emph({pandoc.Str("[figure: " .. alt .. "]")})
  end
  return {}
end
