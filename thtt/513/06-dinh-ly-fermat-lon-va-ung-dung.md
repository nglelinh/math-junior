---
layout: thtt_article
title: "Định lý Fermat lớn và ứng dụng"
slug: "06-dinh-ly-fermat-lon-va-ung-dung"
section: "Lịch sử Toán học"
author: "Hoàng Ngự Huấn (Đại học Mỏ – Địa chất, Hà Nội)"
issue: 513
month: 3
year: 2020
magazine_pages: "17–21"
lang: vi
permalink: /thtt/513/06-dinh-ly-fermat-lon-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/sec-lichsu.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

*(Tóm tắt nội dung lịch sử và giữ nguyên toàn bộ phát biểu toán học, công thức, bài toán ứng dụng cùng danh mục tài liệu tham khảo.)*

## 1–3. Bối cảnh và phát biểu Định lý lớn Fermat

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/fermat.webp' | relative_url }}" alt="Pierre de Fermat (1601–1665)">
  <figcaption>Pierre de Fermat (1601–1665)</figcaption>
</figure>

Bài viết giới thiệu hành trình hơn ba thế kỷ của **Định lý lớn Fermat** do luật sư kiêm nhà toán học người Pháp **Pierre de Fermat** (1601–1665) đề xuất và được **Andrew Wiles** hoàn tất chứng minh (1994, Giải thưởng Abel 2016). Phát biểu của định lý rất ngắn gọn:

> Không tồn tại bộ ba số nguyên dương $x, y, z$ thỏa mãn phương trình
> $$x^n + y^n = z^n$$
> với mọi số tự nhiên $n > 2$.

## 4–7. Từ ghi chú bên lề đến tiến trình nghiên cứu thế kỷ XVIII–XX

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/euler.webp' | relative_url }}" alt="Leonhard Euler (1707–1783)">
  <figcaption>Leonhard Euler (1707–1783)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/gauss.webp' | relative_url }}" alt="Carl Friedrich Gauss (1777–1855)">
  <figcaption>Carl Friedrich Gauss (1777–1855)</figcaption>
</figure>

- Khởi nguồn từ ghi chú bên lề cuốn *Arithmetica* của **Diophantus** (bản dịch Latinh năm 1621), được công bố sau khi Fermat qua đời.
- Các trường hợp riêng đầu tiên được chứng minh bởi **L. Euler** ($n = 3, 4$), **P. G. L. Dirichlet** ($n = 5$, năm 1828) và **G. Lamé** ($n = 7$, năm 1840).
- Năm 1908, **Paul Wolfskehl** lập giải thưởng $100\,000$ Mác Đức thúc đẩy phong trào tìm lời giải, trong khi **C. F. Gauss** từng nhận định thận trọng rằng bài toán biệt lập này chưa thể giải bằng công cụ đương thời.
- Nỗ lực chứng minh định lý đã thúc đẩy sự ra đời của nhiều nhánh đại số và lý thuyết số hiện đại.

## 8–9. Hướng tiếp cận hiện đại và lời giải của Andrew Wiles

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/shimura.webp' | relative_url }}" alt="Goro Shimura (1930–2019)">
  <figcaption>Goro Shimura (1930–2019)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/taniyama.webp' | relative_url }}" alt="Yutaka Taniyama (1927–1958)">
  <figcaption>Yutaka Taniyama (1927–1958)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/frey.webp' | relative_url }}" alt="Gerhard Frey (sinh năm 1944)">
  <figcaption>Gerhard Frey (sinh năm 1944)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/ribet.webp' | relative_url }}" alt="Ken Ribet (sinh năm 1948)">
  <figcaption>Ken Ribet (sinh năm 1948)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/wiles.webp' | relative_url }}" alt="Andrew Wiles (sinh năm 1953)">
  <figcaption>Andrew Wiles (sinh năm 1953)</figcaption>
</figure>

- **Giả thuyết Taniyama–Shimura** (thập niên 1950): liên hệ các đường cong elliptic $y^2 = x^3 + ax^2 + bx + c$ ($a, b, c \in \mathbb{Z}$) với các dạng modular.
- **Gerhard Frey** (1984) đề xuất và **Ken Ribet** chứng minh rằng giả thuyết Taniyama–Shimura kéo theo Định lý lớn Fermat.
- **Andrew Wiles** công bố chứng minh năm 1993 tại Cambridge, khắc phục điểm khuyết do Nick Katz chỉ ra và xuất bản bản hoàn chỉnh năm 1995 trên *Annals of Mathematics*.
- Bài viết cũng nhắc lại ví dụ các **số Fermat** $F_n = 2^{2^n} + 1$ (nguyên tố với $n = 1, 2, 3, 4$ nhưng $641 \mid F_5$) để bàn về câu hỏi liệu Fermat có thực sự sở hữu chứng minh trọn vẹn ở thế kỷ XVII hay không.

## 10. Ứng dụng của định lý lớn Fermat

### Bài toán
*Chứng minh rằng $\sqrt[3]{2}$ là một số vô tỷ.*

**Lời giải.** Giả sử số đã cho là hữu tỷ, khi đó nó có biểu diễn như sau:
$$\sqrt[3]{2} = \frac{p}{q},$$
trong đó $p, q$ là các số tự nhiên, nguyên tố cùng nhau. Biến đổi đẳng thức trên thành:
$$p^3 = 2q^3 = q^3 + q^3.$$

Theo kết quả của định lý lớn Fermat, phương trình cuối không có nghiệm nguyên dương. Vậy điều giả sử của chúng ta là sai. Tức là $\sqrt[3]{2}$ là số vô tỷ.

## Tài liệu tham khảo

1. Simon Singh, *Định lý cuối cùng của Fermat* (Phạm Văn Thiều, Phạm Việt Hưng dịch), NXB Trẻ, 2005.
2. Amir D. Aczel, *Câu chuyện hấp dẫn về bài toán Fermat* (Trần Văn Nhung, Đỗ Trung Hậu, Nguyễn Kim Chi dịch), NXB Giáo dục, 2001.
3. `http://www-history.mcs.stand.ac.uk/HistTopics/Fermat's_last_theorem.html`
4. Nguyễn Duy Thuận, *Đại số tuyến tính*, NXB Đại học Sư phạm, 2004.
5. Nguyễn Hữu Hoan, *Lý thuyết số*, NXB Đại học Sư phạm, 2003.
6. Kenneth H. Rosen, *Elementary Number Theory and its applications*, AT&T, 1993.
7. `http://time.com/4263916/andrew-wiles-abel-prize-fermat-theorem/`
