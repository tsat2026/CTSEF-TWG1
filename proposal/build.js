const fs = require('fs');
const d = require('docx');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, HeadingLevel, AlignmentType,
  Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle,
  LevelFormat, convertInchesToTwip
} = d;

const SRC = process.argv[2];
const OUT = process.argv[3];

const FONT = 'Times New Roman';
const SIZE = 24;          // 12pt in half-points
const DOUBLE = { line: 480, lineRule: 'auto', before: 0, after: 0 };
const TIGHT  = { line: 240, lineRule: 'auto', before: 20, after: 20 };

// --- inline markdown -> TextRun[] -------------------------------------------
function runs(text, baseBold) {
  const out = [];
  // split on **bold**, *italic*, `code`
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(mk(text.slice(last, m.index), {}));
    const tok = m[0];
    if (tok.startsWith('**')) out.push(mk(tok.slice(2, -2), { bold: true }));
    else if (tok.startsWith('`')) out.push(mk(tok.slice(1, -1), { font: 'Courier New' }));
    else out.push(mk(tok.slice(1, -1), { italics: true }));
    last = m.index + tok.length;
  }
  if (last < text.length) out.push(mk(text.slice(last), {}));
  if (!out.length) out.push(mk('', {}));
  if (baseBold) out.forEach(r => { r.__bold = true; });
  return out;
}
function mk(t, opt) {
  return new TextRun(Object.assign({ text: t, font: FONT, size: SIZE }, opt));
}

// --- table ------------------------------------------------------------------
const COLS = [3900, 1150, 1250, 1050, 2010];   // sums to 9360 twips = 6.5in
function cell(text, isHeader, width) {
  const wasBold = /^\*\*.*\*\*$/.test(text.trim());
  const clean = text.replace(/\*\*/g, '').trim();
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    shading: isHeader ? { type: ShadingType.CLEAR, fill: 'EEEEEE' } : undefined,
    margins: { top: 40, bottom: 40, left: 80, right: 80 },
    children: [new Paragraph({
      spacing: TIGHT,
      children: [new TextRun({
        text: clean,
        font: FONT,
        size: 20,                       // 10pt inside the table
        bold: isHeader || wasBold
      })]
    })]
  });
}
function buildTable(rows) {
  const trs = rows.map((cells, i) => new TableRow({
    tableHeader: i === 0,
    children: cells.map((c, j) => cell(c, i === 0, COLS[j]))
  }));
  return new Table({
    columnWidths: COLS,
    width: { size: 9360, type: WidthType.DXA },
    rows: trs
  });
}

// --- parse -------------------------------------------------------------------
const lines = fs.readFileSync(SRC, 'utf8').split('\n');
const children = [];
let i = 0;
while (i < lines.length) {
  const raw = lines[i];
  const line = raw.trim();

  if (!line) { i++; continue; }

  // table block
  if (line.startsWith('|')) {
    const rows = [];
    while (i < lines.length && lines[i].trim().startsWith('|')) {
      const cells = lines[i].trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(s => s.trim());
      if (!cells.every(c => /^-*$/.test(c.replace(/:/g, '')))) rows.push(cells);
      i++;
    }
    children.push(buildTable(rows));
    children.push(new Paragraph({ spacing: { before: 120, after: 0 }, children: [mk('', {})] }));
    continue;
  }

  // figure:  ![caption](file.png)
  const im = line.match(/^!\[(.*?)\]\((.+?)\)$/);
  if (im) {
    const buf = fs.readFileSync(im[2]);
    children.push(new Paragraph({
      spacing: { line: 240, lineRule: 'auto', before: 120, after: 60 },
      alignment: AlignmentType.CENTER,
      children: [new ImageRun({ type: 'png', data: buf,
                                transformation: { width: 545, height: 277 } })]
    }));
    if (im[1]) children.push(new Paragraph({
      spacing: { line: 240, lineRule: 'auto', before: 0, after: 160 },
      alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: im[1], font: FONT, size: 20, italics: true })]
    }));
    i++; continue;
  }

  if (line.startsWith('# ')) {
    children.push(new Paragraph({
      spacing: DOUBLE, alignment: AlignmentType.CENTER,
      children: runs(line.slice(2)).map(r => new TextRun(
        Object.assign({}, r.options, { bold: true, font: FONT, size: SIZE })))
    }));
  } else if (line.startsWith('### ')) {
    children.push(new Paragraph({
      spacing: DOUBLE, keepNext: true,
      children: [new TextRun({ text: line.slice(4), bold: true, italics: true, font: FONT, size: SIZE })]
    }));
  } else if (line.startsWith('## ')) {
    children.push(new Paragraph({
      spacing: DOUBLE, keepNext: true,
      children: [new TextRun({ text: line.slice(3), bold: true, font: FONT, size: SIZE })]
    }));
  } else if (/^\d+\.\s/.test(line)) {
    children.push(new Paragraph({
      spacing: DOUBLE,
      numbering: { reference: 'stages', level: 0 },
      children: runs(line.replace(/^\d+\.\s/, ''))
    }));
  } else {
    const centre = /^Tarun Sathya,/.test(line);
    children.push(new Paragraph({
      spacing: DOUBLE,
      alignment: centre ? AlignmentType.CENTER : AlignmentType.LEFT,
      children: runs(line)
    }));
  }
  i++;
}

const doc = new Document({
  numbering: {
    config: [{
      reference: 'stages',
      levels: [{
        level: 0, format: LevelFormat.DECIMAL, text: '%1.',
        alignment: AlignmentType.START,
        style: { paragraph: { indent: { left: 720, hanging: 360 } },
                 run: { font: FONT, size: SIZE } }
      }]
    }]
  },
  styles: {
    default: {
      document: { run: { font: FONT, size: SIZE }, paragraph: { spacing: DOUBLE } }
    }
  },
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 },           // US Letter
        margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 }  // 1 inch
      }
    },
    children
  }]
});

Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log('wrote', OUT, b.length, 'bytes'); });
