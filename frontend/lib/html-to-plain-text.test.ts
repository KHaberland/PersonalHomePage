import { describe, expect, it } from 'vitest';
import { htmlToPlainText } from './html-to-plain-text';

describe('htmlToPlainText', () => {
  it('removes paragraph wrappers from CKEditor output', () => {
    expect(htmlToPlainText('<p>Hello world</p>')).toBe('Hello world');
  });

  it('removes trailing nbsp entities', () => {
    expect(
      htmlToPlainText('<p>I understand welding end to end&nbsp;</p>')
    ).toBe('I understand welding end to end');
  });

  it('collapses multiple paragraphs into one line', () => {
    expect(htmlToPlainText('<p>Line one</p><p>Line two</p>')).toBe(
      'Line one Line two'
    );
  });

  it('decodes common HTML entities after stripping tags', () => {
    expect(
      htmlToPlainText('<p><i>Book &quot;MIG / MAG&quot; &amp; gases</i></p>')
    ).toBe('Book "MIG / MAG" & gases');
  });

  it('keeps thickness comparison signs that look like broken HTML tags', () => {
    expect(
      htmlToPlainText(
        '<p>Select: < 10 (5) mm — less than 10(5) mm; > 10 (5) mm - more than 10 (5) mm</p>'
      )
    ).toBe(
      'Select: < 10 (5) mm — less than 10(5) mm; > 10 (5) mm - more than 10 (5) mm'
    );
  });
});
