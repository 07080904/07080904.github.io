#!/usr/bin/env ruby
# SOLO per il Docker locale (vedi docker-compose.yml): legge fittizio.md e scrive
# _data/turni.json al posto di build_calendar.py. Su GitHub non viene mai eseguito.
require "json"

root = File.expand_path("..", __dir__)

nomi = {}
File.read(File.join(root, "coinquilini.md")).each_line do |riga|
  nomi[$1.to_i] = $2.strip if riga =~ /^coinquilino(\d+):\s*(.+)$/
end
numeri = nomi.invert

mesi = []
generato = nil
File.read(File.join(root, "fittizio.md")).each_line do |riga|
  riga = riga.strip
  next if riga.empty? || riga =~ /^Domenica\b/
  if riga =~ /^Aggiornato il (\d{2}\/\d{2}\/\d{4})/
    generato ||= $1
  elsif riga =~ /^\d{2}\/\d{2}\s/
    data, cucina, bagno, riposo = riga.split(/\s+/)
    mesi.last["turni"] << {
      "data" => data,
      "cucina" => cucina, "cucina_n" => numeri[cucina],
      "bagno" => bagno,   "bagno_n" => numeri[bagno],
      "riposo" => riposo, "riposo_n" => numeri[riposo]
    }
  else
    mesi << { "nome" => riga.sub(/\s+\d{4}$/, ""), "titolo" => riga, "turni" => [] }
  end
end

abort "fittizio.md: servono 2 mesi" if mesi.size < 2

Dir.mkdir(File.join(root, "_data")) unless Dir.exist?(File.join(root, "_data"))
File.write(File.join(root, "_data", "turni.json"),
           JSON.pretty_generate("generato" => generato, "anno" => generato[-4..].to_i,
                                "nomi" => [nomi[1], nomi[2], nomi[3]], "corrente" => mesi[0], "prossimo" => mesi[1]))
puts "Dati FITTIZI caricati da fittizio.md"
