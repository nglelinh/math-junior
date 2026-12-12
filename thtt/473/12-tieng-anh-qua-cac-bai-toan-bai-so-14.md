---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 14 & Bài dịch số 11"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-14
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội), Hồ Hải (Hà Nội)"
issue: 473
month: "11"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/473/12-tieng-anh-qua-cac-bai-toan-bai-so-14/
---

## Bài số 14

**Problem.** *Find the number of natural numbers such that in their decimal representations, the digits are strictly decreasing from left to right.*

**Remark.** There are several solutions for this problem. The following one is suggested by two students T. Hoang and D. Bac (grade 12, HSGS).

**Solution.** Consider the following sequence $9\; 8\; 7\; 6\; 5\; 4\; 3\; 2\; 1\; 0$. There are $10$ positions to place the digits $9, 8, \ldots, 1, 0$. Now, the given problem is reduced to the following one: among $10$ positions, we will choose a few (at least one) positions to place the number "$1$" in and we place "$0$" in the remain positions. For example, the number $9410$ corresponds to $1000010011$; $3$ corresponds to $0000001000$, and so on,…

There are $2^{10} - 1 = 1023$ such binary sequences (we do not count the binary sequence $0000000000$). Therefore there are $1023$ required numbers.

### Từ vựng
- *natural numbers*: số tự nhiên
- *decimal representation*: biểu diễn thập phân
- *digit*: chữ số
- *HSGS (High school for gifted students)*: Trường THPT chuyên KHTN, ĐHQG Hà Nội
- *sequence*: dãy số
- *correspond*: tương ứng
- *binary*: nhị phân

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

---

## Bài dịch số 11

**Bài toán.** *Cho mảnh giấy hình chữ nhật kích thước $15\text{ cm} \times 20\text{ cm}$, ta gấp nó dọc theo một đường chéo. Tính diện tích phần chung của hai nửa mặt giấy? (Câu 12, Đề thi HOMC 2014).*

**Lưu ý.** Chúng ta đã đưa ra một lời giải cho bài toán này. Bây giờ chúng ta sẽ đưa ra một lời giải khác bằng cách sử dụng hình học giải tích.

**Lời giải (Solution).** Chọn hệ trục tọa độ như hình vẽ. Ta cần diện tích tam giác $BFD$. Vì chúng ta đã biết độ dài đường cao $BA$ của tam giác này, bài toán quy về tính cạnh đáy $FD$. Điều này sẽ thực hiện được nếu tìm được tọa độ của điểm $F$. Cách tìm như sau: Trước tiên ta tìm tọa độ của điểm $E$, sau đó viết PT đường thẳng qua $B$ và $E$. Giao điểm của đường thẳng này với trục tọa độ $Ox$ là điểm $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/tieng-anh-bai-dich-11.svg' | relative_url }}" alt="Hình vẽ Bài dịch số 11 — Gấp mảnh giấy hình chữ nhật theo đường chéo">
  <figcaption>Hình vẽ Bài dịch số 11</figcaption>
</figure>

*Tìm $E$:* Ta có $BE$ vuông góc với $DE$, do đó $BD$ vuông góc với $CE$. Các tính chất hình học sau được chuyển qua tính chất đại số: $\overrightarrow{BE} \cdot \overrightarrow{DE} = 0$ và $\overrightarrow{CE} \cdot \overrightarrow{BD} = 0$. Giả sử tọa độ điểm $E$ là $(a, b)$. Ta có hệ phương trình

$$\begin{cases} a(a - 4) + b(b - 3) = 0 & (1) \\ (a - 4)4 + (b - 3)(-3) = 0. & (2) \end{cases}$$

Từ $(2)$ có $b = \dfrac{4a - 7}{3}$. Thay $b = \dfrac{4a - 7}{3}$ vào $(1)$, ta được một phương trình bậc hai ẩn là $a$. Giải phương trình này ta được $a = 4$ hoặc $a = \dfrac{28}{25}$. Vì vậy $a = \dfrac{28}{25}$ là hoành độ của điểm $E$ (ta không chọn $a = 4$ vì $E \equiv C$). Suy ra $b = \dfrac{-21}{25}$.

*Phương trình đường thẳng qua $B$ và $E$:*

$$\frac{x}{\dfrac{28}{25}} = \frac{y - 3}{\dfrac{-21}{25} - 3}. \qquad (3)$$

*Tìm hoành độ $F$:* Thay $y = 0$ vào $(3)$, ta được $x = \dfrac{7}{8}$. Từ đó $FD = 4 - \dfrac{7}{8} = \dfrac{25}{8}$. Do đó diện tích tam giác $BFD$ (trong hình vẽ) là $\dfrac{1}{2} \cdot 3 \cdot \dfrac{25}{8} = \dfrac{75}{16}$.

Vậy diện tích cần tính ở đề bài là $25 \cdot \dfrac{75}{16} = \dfrac{1875}{16}$ (ta phải nhân thêm với $25$ vì hình chữ nhật xét trong lời giải có kích thước $3\text{ cm} \times 4\text{ cm}$, còn mảnh giấy hình chữ nhật ở đề bài có kích thước $15\text{ cm} \times 20\text{ cm}$).

*Nhận xét.* Tuyên dương các bạn có lời giải dịch tốt ở Hải Dương, Hưng Yên, Nghệ An, Bến Tre và Vĩnh Long. *(Hồ Hải, Hà Nội)*
