---
layout: thtt_article
title: "Eratosthenes — Nhà toán học, nhà thiên văn học cổ Hy Lạp"
slug: 11-eratosthenes-nha-toan-hoc-nha-thien-van-hoc-co-hy-lap
section: "Bạn có biết"
author: "Trần Đình Viện (Hà Nội)"
issue: 472
month: "10"
year: 2016
magazine_pages: "29–30"
pages: [31, 32]
lang: vi
permalink: /thtt/472/11-eratosthenes-nha-toan-hoc-nha-thien-van-hoc-co-hy-lap/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/eratosthenes-portrait.webp' | relative_url }}" alt="Chân dung Eratosthenes">
  <figcaption>Eratosthenes (-276 – -194)</figcaption>
</figure>

*Eratosthenes sinh năm $-276$ tại Cyrene (ngày nay thuộc Lybia), mất năm $-194$ tại Alexandria (Ai Cập) là nhà Toán học, Địa lý và Thiên văn Hy Lạp. Người cùng thời gọi ông là Bêta ($\beta$) do ông là người nổi tiếng thứ hai (không biết ai là người nổi tiếng nhất: Acsimét hay Ơclit?).*

### I. VỀ TOÁN HỌC

Ông tìm ra **thuật toán tìm các số nguyên tố trong dãy số tự nhiên từ $1, 2, \dots, n$ gọi là Sàng Eratosthenes**.

**Thí dụ.** Tìm các số nguyên tố trong dãy số từ $1$ đến $100$ gồm các bước: Lập dãy số $2, \dots, 100$.

| | | | | | | | | | |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| | **2** | **3** | 4\* | **5** | 6\* | **7** | 8\* | 9\*\* | 10\* |
| **11** | 12\* | **13** | 14\* | 15\*\* | 16\* | **17** | 18\* | **19** | 20\* |
| 21\*\* | 22\* | **23** | 24\* | \*25 | 26\* | 27\*\* | 28\* | **29** | 30\* |
| **31** | 32\* | 33\*\* | 34\* | \*35 | 36\* | **37** | 38\* | 39\*\* | 40\* |
| **41** | 42\* | **43** | 44\* | \*45 | 46\* | **47** | 48\* | \*\*49 | 50\* |
| 51\*\* | 52\* | **53** | 54\* | \*55 | 56\* | 57\*\* | 58\* | **59** | 60\* |
| **61** | 62\* | \*\*63 | 64\* | \*65 | 66\* | **67** | 68\* | 69\*\* | 70\* |
| **71** | 72\* | **73** | 74\* | 75\*\* | 76\* | \*\*77 | 78\* | **79** | 80\* |
| 81\*\* | 82\* | **83** | 84\* | \*85 | 86\* | 87\*\* | 88\* | **89** | 90\* |
| \*\*91 | 92\* | 93\*\* | 94\* | \*95 | 96\* | **97** | 98\* | 99\*\* | 100\* |

- **Bước 1:** Để lại số nguyên tố $p = 2$, gạch tất cả các bội số của $2$ (cho dấu `*`).
- **Bước 2:** Để lại $3$ và gạch các bội số của $3$ bằng cách đánh dấu `**`.
- **Bước 3:** Để lại $5$ và gạch các bội số của $5$ bằng cách đánh dấu `*` ở trước số đó.
- **Bước 4:** Để lại $7$ và gạch các bội số của $7$ bằng cách đánh dấu `**` ở trước. Các bội số của $11$ đã bị gạch.
- **Bước 5:** Các số không bị gạch đều là số nguyên tố trong phạm vi $100$, gồm: **2, 3, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97** (cùng với số **5**, tổng cộng $25$ số nguyên tố; bản in liệt kê thiếu số $5$ và ghi $24$ số).

Tương truyền, sau khi tìm ra thuật toán trên, ông lấy lá cọ có ghi tất cả các số từ $2$ đến $100$, rồi chọc thủng các hợp số; chiếc lá cọ chứa các số nguyên tố còn lại như một cái sàng (dân ta có câu *lọt sàng xuống nia*). Nên thuật toán được đặt tên là **Sàng Eratosthenes**.

---

### II. VỀ THIÊN VĂN

#### Đo bóng nắng Mặt trời suy ra chu vi Quả đất
Thành phố Xyene ở gần chí tuyến Bắc (vĩ tuyến $23^\circ{,}5$). Thành phố Alexandria cùng kinh tuyến với Xyene nhưng có vĩ độ cao hơn.

Vào ngày Hạ chí ($21/6$), giữa trưa ở Xyene, Mặt trời ở Thiên đỉnh (đứng bóng), người ta nhìn thấy ảnh Mặt trời dưới đáy một giếng sâu ở trong thành phố.

Cũng vào giữa trưa ngày Hạ chí năm sau tại Alexandria (phải chờ năm sau Eratosthenes mới có mặt ở Alexandria được), **bóng Mặt trời nghiêng một góc $a = 7^\circ 2' = 7^\circ{,}033$**. $a$ là góc tạo bởi tia sáng Mặt trời và đường thẳng đứng tại Alexandria vào lúc chính trưa. Ta có $a =$ độ lớn $\widehat{AOX}$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/eratosthenes-trai-dat.svg' | relative_url }}" alt="Sơ đồ đo chu vi Trái đất của Eratosthenes">
  <figcaption>Sơ đồ kinh tuyến BAXN qua Alexandria (A) và Xyene (X): $B$ — cực Bắc, $N$ — cực Nam của Trái đất, $\widehat{AOX} = a$</figcaption>
</figure>

Độ dài cung $\wideparen{AX}$, tức khoảng cách giữa hai thành phố đo được là $5000$ stadion (đơn vị đo chiều dài của Ai Cập thời đó, $1\text{ stadion} = 157\text{ m},5$). Suy ra chu vi Quả đất:

$$2p = 5000 \times 360 : 7{,}03 \approx 252808\text{ stadion} = 39817\text{ km}.$$

Sai số không quá $1\%$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/eratosthenes-tia-sang.svg' | relative_url }}" alt="Góc nghiêng tia sáng Mặt trời tại Alexandria">
  <figcaption>Góc nghiêng $a$ của tia sáng Mặt trời so với chiều thẳng đứng tại Alexandria vào giữa trưa ngày Hạ chí</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/ban-do-xyene-alexandria.webp' | relative_url }}" alt="Bản đồ có vị trí của Xyene và Alexandria">
  <figcaption>Bản đồ có vị trí của Xyene và Alexandria</figcaption>
</figure>
