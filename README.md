# ENG 160 Portfolio

Open this folder in Visual Studio Code. Open index.html in your browser to preview the website.

## Documents

The PDFs in the documents folder use these filenames:

- Deliverable - Instructions_Revised.pdf
- Track Your Work Hours_Revised.pdf
- Deliverable - Recommendation Memo_Revised.pdf
- ShiftSync_User_Manual_Revised.pdf
- Resume_Sam_Straight_Revised.pdf

The website links point to these files. If you replace a PDF, keep its filename or update the corresponding link in index.html. Review the PDFs for personal information before publishing publicly.

## Document previews

The images folder includes provisional screenshots for the instructions, flyer and memo, and placeholder images for the user manual and resume. After adding your final PDFs, replace the matching JPG files with screenshots of the actual documents (cropped to the page, without personal contact details). Keep the same filenames. For the instructions, use the instruction page rather than the memo page.

Alternatively, generate all previews from the final PDFs using Python:

    python -m pip install pymupdf
    python make-previews.py

The script is optional and is not needed on GitHub Pages. Review resume contact information before generating and publishing its preview. In index.html, remove the word "(placeholder)" from the manual and resume image alt text after replacing their previews.

## Writing

In index.html, replace the bracketed placeholders in the introduction, career objective, and reflection with your own writing. Use a separate paragraph tag for each paragraph, for example:

    <p>Your paragraph here.</p>

Remove the placeholder class when replacing the placeholder. The narrative introduction and course reflection each need 250–500 words. Review the assignment instructions and syllabus for the required content.

## GitHub Pages

1. Create a repository on GitHub.
2. Upload index.html, css, images, and documents to the repository root (not inside an extra folder).
3. Open Settings > Pages.
4. Under Build and deployment, choose Deploy from a branch, select main and / (root), then Save.
5. Once the site is published, open its URL and test every document link and navigation link before submitting the URL in D2L.
