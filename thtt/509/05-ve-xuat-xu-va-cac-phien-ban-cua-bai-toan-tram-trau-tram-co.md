---
layout: thtt_article
title: "Về xuất xứ và các phiên bản của bài toán trăm trâu trăm cỏ"
slug: 05-ve-xuat-xu-va-cac-phien-ban-cua-bai-toan-tram-trau-tram-co
section: "Lịch sử Toán học"
author: "Đoàn Thị Lệ (National Tsing-Hua University, Taiwan), Tạ Duy Phượng (Viện Toán học), Cung Thị Kim Thành, Phan Ánh Tuyết (Thạc sĩ Hán Nôm)"
issue: 509
month: "11"
year: 2019
magazine_pages: "16–20"
pages: [18, 19, 20, 21, 22]
lang: vi
permalink: /thtt/509/05-ve-xuat-xu-va-cac-phien-ban-cua-bai-toan-tram-trau-tram-co/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Mục Lịch sử Toán học">
</figure>

## 1. Dẫn nhập

Bài toán *"Trăm trâu trăm cỏ, trâu đứng ăn năm, trâu nằm ăn ba, Lụ khụ trâu già, Ba con một bó. Hỏi bao nhiêu trâu đứng, trâu nằm và trâu già?"* là bài toán khá quen thuộc và thường được ghi chú trong các sách là *Bài toán cổ* hay *Toán dân gian*. Cũng còn có một số phiên bản khác, thí dụ: *"..., Tung tăng nghé hoa, ba con một bó, ..."*, *"..., Còn lại nghé hoa, ba con một bó, ..."*, hay (xem [1], trang 89): *"Một trăm con trâu, Một trăm bó cỏ, Trâu đứng ăn năm, Trâu nằm ăn ba, Ba con trâu già, Chỉ ăn một bó. Tính xem trong đó, Mỗi loại mấy trâu?"*

Sự đa dạng trong phát biểu bài toán này gợi ý các tác giả đi tìm hiểu xuất xứ và các phiên bản của bài toán *Trăm trâu trăm cỏ*.

## 2. Bài toán *Trăm trâu trăm cỏ* trên thế giới

Gốc của bài toán *Trăm trâu trăm cỏ* được các nhà nghiên cứu lịch sử toán gọi là bài toán *Một trăm con gà*, được tìm thấy trong 張丘建算經 (*Trương Khâu Kiến toán kinh* – Zhang Qiujian suanjing – Mathematical Treatise of Zhang Qiujian) của nhà toán học Trung Quốc 張丘建 (*Trương Khâu Kiến* – Zhang Qiujian) được viết vào khoảng cuối thế kỉ V, xem [4].

Bài toán *100 con gà* được phát biểu như sau.

**Bài 1** *(Trương Khâu Kiến Toán kinh, cuối thế kỉ V, Bài toán 38, Quyển 3, xem [8], trang 397 và [4], trang 308)*. *Có 100 quan mua được 100 con gà. Gà trống giá 5 quan, gà mái giá 3 quan và ba con gà con giá 1 quan. Hỏi mua được bao nhiêu gà các loại?*

**Cách giải 1** *(Đưa về hệ hai phương trình hai ẩn phụ thuộc ẩn thứ ba)*. Dưới ngôn ngữ hiện đại, đây là dạng toán giải hệ phương trình nghiệm nguyên. Gọi $x, y, z$ tương ứng là số gà trống, gà mái và gà con ($x, y, z$ là các số nguyên, không âm). Theo bài ra ta có hệ

$$\begin{cases} x + y + z = 100 \\ 5x + 3y + \dfrac{z}{3} = 100. \end{cases}$$

Biểu diễn $y$ và $z$ theo $x$ ta được:

$$(1) \Leftrightarrow \begin{cases} y + z = 100 - x \\ 3y + \dfrac{z}{3} = 100 - 5x \end{cases} \Leftrightarrow \begin{cases} y + z = 100 - x \\ 9y + z = 300 - 15x \end{cases} \Leftrightarrow \begin{cases} y = 25 - \dfrac{7}{4}x = 25 - x - \dfrac{3}{4}x \\ z = 75 + \dfrac{3}{4}x. \end{cases}$$

Vì $x, y, z$ là các số nguyên nên $x = 4t,\; y = 25 - 7t,\; z = 75 + 3t,\; t \in \mathbb{Z}$. Vì $0 \le x, y, z \le 100$ nên đáp số được cho trong bảng dưới đây.

| Gà trống | Giá | Gà mái | Giá | Gà con | Giá | Tổng gà | Tổng giá |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 4 | 20 | 18 | 54 | 78 | 26 | 100 | 100 |
| 8 | 40 | 11 | 33 | 81 | 27 | 100 | 100 |
| 12 | 60 | 4 | 12 | 84 | 28 | 100 | 100 |
| 0 | 0 | 25 | 75 | 75 | 25 | 100 | 100 |

*Trương Khâu Kiến* đã tìm ra tất cả các nghiệm, trừ nghiệm cuối cùng, vì Ông quan niệm *gà phải có thật* (nghiệm phải là số nguyên dương).

**Cách giải 2** *(Phương pháp thế)*. Rút $z = 100 - x - y$ từ phương trình đầu và thay vào phương trình sau, ta được $7x + 4y = 100$. Do đó $y = 25 - \dfrac{7}{4}x$. Vì $y$ và $x$ nguyên nên $x$ phải là bội của 4 và $x = 4t,\; y = 25 - 7t,\; z = 100 - (25 - 7t) - 4t = 75 + 3t$ với $t = 0, 1, 2, 3$. Đáp số được cho trong bảng trên.

Bài toán *100 con gà* dẫn đến giải hệ phương trình vô định (tìm nghiệm nguyên của phương trình với các hệ số nguyên) dạng:

$$\begin{cases} x + y + z = N \\ ax + by + \dfrac{z}{c} = N \end{cases}$$

với $a, b, c$ và $N$ là các số nguyên dương. Bài toán *100 con gà* có rất nhiều phiên bản trong các sách toán khác trên thế giới (Trung Quốc, Ấn Độ, Ai Cập, châu Âu, ..., xem [3]–[8]), với *gà trống, gà mái, gà con* được thay bằng *các loại chim, các loại động vật hoặc người*. Bài viết liệt kê một số bài toán dạng *100 con gà* trong các sách toán cổ. Vì hệ phương trình vô định đã có quy tắc giải (xem Bài 1, hay [1], [2]), nên dưới đây không trình bày lời giải, mà chỉ có đáp số.

**Bài 2** *(Chân Loan – Zhen Luan, 甄鸞, 535–566, Trung Quốc, [8])*. $a = 5,\; b = 4,\; c = 4,\; N = 100$.

*Giải.* Ta có $\begin{cases} x + y + z = 100 \\ 5x + 4y + \dfrac{z}{4} = 100. \end{cases}$ Đáp số: $(x, y, z) = (0, 20, 80);\; (15, 1, 84)$. *Zhen Luan* chỉ cho một đáp số: $(15, 1, 84)$.

**Bài 3** *(Zhen Luan, [8])*. $a = 4,\; b = 3,\; c = 3,\; N = 100$.

*Giải.* Ta có $\begin{cases} x + y + z = 100 \\ 4x + 3y + \dfrac{z}{3} = 100. \end{cases}$ Đáp số: $(0, 25, 75);\; (8, 14, 78);\; (16, 3, 81)$. *Zhen Luan* thiếu đáp số: $x = 0,\; y = 25,\; z = 75$.

*Alcuin* (khoảng 735–804), người Pháp gốc Anh, được các nhà viết lịch sử toán coi là nhà toán học châu Âu đầu tiên viết về bài toán *100 con gà* (trong cuốn sách *Propositiones Alcuini Doctoris Caroli Magni Imperatoris Ad Acuendos Juvenes – Propositions for Sharpening Youths*).

**Bài 4** *(Alcuin, [3], Bài số 5)*. *Một người mua nói: Tôi muốn mua 100 con lợn với 100 denarius (tiền cổ La Mã) sao cho lợn đực với giá 10 denarius, lợn cái giá 5 denarius và hai con lợn con giá 1 denarius. Hỏi mua được bao nhiêu lợn đực, lợn cái và lợn con sao cho không thừa không thiếu cả lợn lẫn tiền?*

*Giải.* Gọi $x, y, z$ là số lợn đực, lợn cái và lợn con. Theo bài ra ta có hệ phương trình:

$$\begin{cases} x + y + z = 100 \\ 10x + 5y + \dfrac{z}{2} = 100. \end{cases}$$

Đáp số: $x = 1,\; y = 9,\; z = 90$.

**Bài 5a** *(Alcuin, [3], Bài số 33)*. *Một ông chủ chia 30 đấu ngũ cốc cho 30 đầy tớ như sau: Đàn ông được 3 đấu, phụ nữ được 2 đấu và trẻ em được nửa đấu. Hỏi có bao nhiêu đàn ông, phụ nữ và trẻ em?*

**Bài 5b** *(Fibonacci, khoảng 1170–1250, nhà toán học Italia, Liber Abaci (in năm 1202) – Book of Calculations – Sách về tính toán, Chương 11 [7], trang 256)*. *Một người mua 30 con chim, gồm gà gô, bồ câu và chim sẻ. Ông ta mua gà gô với giá 3 denarius, bồ câu với giá 2 dinarius và 2 chim sẻ giá 1 dinarius, tức là 1 chim sẻ giá $\dfrac{1}{2}$ dinarius. Tính xem ông ta mua bao nhiêu chim mỗi loại?*

*Giải.* Gọi $x, y, z$ là số đàn ông, phụ nữ, và trẻ con (tương ứng, số gà gô, bồ câu và chim sẻ). Theo bài ra ta có hệ phương trình

$$\begin{cases} x + y + z = 30 \\ 3x + 2y + \dfrac{z}{2} = 30. \end{cases}$$

Đáp số: $(0, 10, 20);\; (3, 5, 22);\; (6, 0, 24)$. *Alcuin* chỉ cho một đáp số $x = 3,\; y = 5,\; z = 22$.

**Bài 5c** *(Alcuin, [3], Bài số 34)*. Đầu bài như Bài 5a với một sai khác là $N = 100$.

*Giải.* Theo bài ra ta có hệ phương trình $\begin{cases} x + y + z = 100 \\ 3x + 2y + \dfrac{z}{2} = 100. \end{cases}$

Đáp số: $(2, 30, 68);\; (5, 25, 70);\; (8, 20, 72);\; (11, 15, 74);\; (14, 10, 76);\; (17, 5, 78);\; (20, 0, 80)$. *Alcuin* chỉ cho một đáp số: $x = 11,\; y = 15,\; z = 74$.

**Bài 5d** *(Alcuin, [3], Bài số 32)*. Đầu bài như Bài 5a với một sai khác là $N = 20$.

*Giải.* Theo bài ra ta có hệ phương trình $\begin{cases} x + y + z = 20 \\ 3x + 2y + \dfrac{z}{2} = 20. \end{cases}$ Đáp số: $x = 1,\; y = 5,\; z = 14$.

**Bài 6a** *(Alcuin, [3], Bài số 47)*. *Một giám mục chia 12 ổ bánh mì cho 12 tăng lữ. Ông ta quy định rằng mỗi linh mục được nhận 2 ổ bánh, mỗi trợ tế một nửa ổ, còn mỗi giám sinh $\dfrac{1}{4}$ ổ. Hãy cho biết số linh mục, số trợ tế và số giám sinh.*

**Bài 6b** *(Fibonacci, [7], trang 257)*. *Một người định dùng 12 denarius mua 12 con chim, gồm gà gô, bồ câu và chim sẻ. Gà gô giá 2 denarius, 2 bồ câu giá 1 dinarius và 4 chim sẻ giá 1 dinarius. Tính xem ông ta mua bao nhiêu chim mỗi loại.*

*Giải.* Gọi $x, y, z$ là linh mục, trợ tế và giám sinh (gà gô, bồ câu và chim sẻ). Theo bài ra ta có:

$$\begin{cases} x + y + z = 12 \\ 2x + \dfrac{y}{2} + \dfrac{z}{4} = 12. \end{cases}$$

Đáp số: $(4, 8, 0);\; (5, 1, 6)$. *Alcuin* và *Fibonacci* chỉ cho một đáp số $x = 5,\; y = 1,\; z = 6$.

**Bài 7** *(Alcuin, [3], Bài số 38)*. *Một người muốn mua 100 con vật khác nhau bằng 100 đồng tiền vàng. Ông ấy trả 3 đồng vàng cho một con ngựa, 1 đồng vàng cho một con bò và 1 đồng vàng cho 24 con cừu. Hỏi có bao nhiêu ngựa, bò và cừu?*

*Giải.* Gọi $x, y, z$ là số ngựa, bò và cừu. Theo bài ra ta có hệ phương trình: $\begin{cases} x + y + z = 100 \\ 3x + y + \dfrac{z}{24} = 100. \end{cases}$

Đáp số: $(0, 100, 0);\; (23, 29, 48)$. *Alcuin* chỉ cho một đáp số $x = 23,\; y = 29,\; z = 48$.

**Bài 8a** *(Alcuin, [3], Bài số 39)*. *Một người muốn mua 100 con vật bằng 100 đồng tiền. Ông ấy lệnh cho người phục vụ trả 5 đồng cho một con lạc đà, 1 đồng cho một con lừa và 1 đồng cho 20 con cừu. Hỏi có bao nhiêu lạc đà, lừa và cừu?*

**Bài 8b** *(Abū Kāmil, khoảng 850–930, nhà toán học Ai Cập, [5]; [6], trang 199)*. *Có 100 đồng tiền để mua 100 con vịt, gà và chim sẻ. Vịt giá 5 đồng, một con gà giá 1 đồng và 20 chim sẻ giá 1 đồng. Hỏi bạn mua được bao nhiêu con mỗi loại?*

*Giải.* Gọi $x, y, z$ là lạc đà, lừa và cừu (vịt, gà, chim sẻ). Theo bài ra ta có hệ phương trình: $\begin{cases} x + y + z = 100 \\ 5x + y + \dfrac{z}{20} = 100. \end{cases}$

Đáp số (*Abū Kāmil*): $(0, 100, 0);\; (19, 1, 80)$. *Alcuin* chỉ cho một đáp số $x = 19,\; y = 1,\; z = 80$.

Các bài toán trên đều dẫn đến giải (tìm nghiệm nguyên) hệ hai phương trình ba ẩn với các hệ số nguyên. Từ đây, bằng phép đưa về hệ hai phương trình bậc nhất hoặc bằng phương pháp thế (xem lời giải Bài 1), ta đưa về giải phương trình bậc nhất hai ẩn (phương trình Diophantus). Nghiệm phụ thuộc vào một tham số nguyên. Nghiệm của phương trình Diophantus bậc nhất $n$ ẩn sẽ chứa $n - 1$ tham số tự do (xem [2], trang 72). Các ví dụ và bài tập dưới đây là hệ hai phương trình với bốn (năm) ẩn dẫn đến phương trình bậc nhất ba (bốn) ẩn, nghiệm phụ thuộc vào hai (ba) tham số, là những bài trong các sách toán cổ trên thế giới, nhưng còn ít gặp trong sách toán Việt Nam.

**Bài 9** *(Śrīdharacārya, khoảng 850–950, nhà toán học Ấn Độ)*. *Có 100 đồng tiền để mua 100 con bồ câu, sếu, thiên nga và công. Chim bồ câu giá 3 rupi cho 5 con, 7 con sếu giá 5 rupi, 9 thiên nga giá 7 rupi và 3 con công giá 9 rupi. Hỏi mua được bao nhiêu con mỗi loại?*

*Giải.* Gọi $x, y, z, u$ là số bồ câu, sếu, thiên nga và công. Theo bài ra ta có hệ phương trình:

$$\begin{cases} x + y + z + u = 100 \\ \dfrac{3}{5}x + \dfrac{5}{7}y + \dfrac{7}{9}z + 3u = 100. \end{cases}$$

Thế $x = 100 - y - z - u\; (1)$ vào phương trình thứ hai ta được:

$$\frac{3}{5}(100 - y - z - u) + \frac{5}{7}y + \frac{7}{9}z + 3u = 100 \Leftrightarrow \frac{4}{35}y + \frac{8}{45}z + \frac{12}{5}u = 40$$

$$\Leftrightarrow 9y + 189u + 14z = 3150 \Leftrightarrow y = -21u - z - \frac{5}{9}z + 350.$$

Vì $y, u, z$ nguyên nên $z = 9k,\; k$ nguyên. Suy ra $y = 350 - 14k - 21u$. Từ phương trình (1) ta có:

$$x = 100 - u - y - z = 100 - (350 - 14k - 21u) - 9k - u = 5k + 20u - 250.$$

Vì $0 \le x, y, z, u \le 100$ nên

$$\begin{cases} 0 \le u \le 100;\quad 0 \le z = 9k \le 100; \\ 0 \le x = 5k + 20u - 250 \le 100; \\ 0 \le y = 350 - 14k - 21u \le 100. \end{cases}$$

Từ đây ta đi đến 26 đáp số:

| $u$ | 13 | 14 | 15 | 16 | 13 | 14 | 15 | 16 | 12 | 13 | 14 | 15 | 12 | 13 | 14 | 12 | 13 | 14 | 12 | 13 | 11 | 12 | 11 | 12 | 11 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $x$ | 10 | 30 | 50 | 70 | 15 | 35 | 55 | 75 | 0 | 20 | 40 | 60 | 5 | 25 | 45 | 10 | 30 | 50 | 15 | 35 | 0 | 20 | 5 | 25 | 10 | 0 |
| $y$ | 77 | 56 | 35 | 14 | 63 | 42 | 21 | 0 | 70 | 49 | 28 | 7 | 56 | 35 | 14 | 42 | 21 | 0 | 28 | 7 | 35 | 14 | 21 | 0 | 7 | 0 |
| $z$ | 0 | 0 | 0 | 0 | 9 | 9 | 9 | 9 | 18 | 18 | 18 | 18 | 27 | 27 | 27 | 36 | 36 | 36 | 45 | 45 | 54 | 54 | 63 | 63 | 72 | 90 |

**Bài 10** *(Fibonacci, [7], trang 257)*. *Một con gà gô giá 3 denarius, một con chim bồ câu giá 2 denarius, chim cu đất giá $\dfrac{1}{2}$ denarius và chim sẻ giá $\dfrac{1}{4}$ denarius. Tôi sẽ dùng 30 denarius để mua 30 con chim. Hỏi bao nhiêu chim mỗi loại?*

*Giải.* Gọi $x, y, z, u$ là số gà gô, bồ câu, chim cu đất và chim sẻ. Theo bài ra ta có hệ phương trình:

$$\begin{cases} x + y + z + u = 30 \\ 3x + 2y + \dfrac{1}{2}z + \dfrac{1}{4}u = 30 \end{cases} \Leftrightarrow \begin{cases} x + y + z + u = 30 & (1) \\ 12x + 8y + 2z + u = 120 & (2). \end{cases}$$

Trừ (2) cho (1) ta được: $11x + 7y + z = 90 \Leftrightarrow z = 90 - 11x - 7y\; (3)$.

Từ điều kiện $0 \le x, y, z, u \le 30$ và các phương trình (3), (1) ta được 26 nghiệm cho trong bảng sau:

| $x$ | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 5 | 5 | 5 | 6 | 6 | 6 | 6 | 7 | 7 | 8 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y$ | 10 | 11 | 12 | 9 | 10 | 11 | 7 | 8 | 9 | 5 | 6 | 7 | 8 | 4 | 5 | 6 | 3 | 4 | 5 | 0 | 1 | 2 | 3 | 0 | 1 | 0 |
| $z$ | 20 | 13 | 6 | 16 | 9 | 2 | 19 | 12 | 5 | 22 | 15 | 8 | 1 | 18 | 11 | 4 | 14 | 7 | 0 | 24 | 17 | 10 | 3 | 13 | 6 | 2 |
| $u$ | 0 | 6 | 12 | 4 | 10 | 16 | 2 | 8 | 14 | 0 | 6 | 12 | 18 | 4 | 10 | 16 | 8 | 14 | 20 | 0 | 6 | 12 | 18 | 10 | 16 | 20 |

*Fibonacci* chỉ tìm ra hai nghiệm: $x_1 = 7,\; y_1 = 1,\; z_1 = 6,\; u_1 = 16;\; x_2 = 4,\; y_2 = 6,\; z_2 = 4,\; u_2 = 16$.

**Bài 11** *(Abū Kāmil, [5]; [6], trang 201)*. *Dùng 100 đồng tiền để mua 100 con chim gồm bốn loại: ngỗng giá 4 đồng một con, gà giá 1 đồng một con, bồ câu giá 1 đồng hai con và 1 đồng mua được 10 con chim sáo đá. Hỏi mua được bao nhiêu con mỗi loại?*

*Giải.* Gọi $x, y, z, u$ tương ứng là số ngỗng, gà, bồ câu và chim sáo đá. Theo bài ra ta có hệ

$$\begin{cases} x + y + z + u = 100 & (1) \\ 4x + y + \dfrac{z}{2} + \dfrac{u}{10} = 100 & (2). \end{cases}$$

Trừ (2) cho (1) ta được $x = \dfrac{z}{6} + \dfrac{3u}{10}$.

- TH1: Nếu $z = 6k$ thì $x = k + \dfrac{3u}{10}$. Vậy $u = 10n$. Khi ấy $x = k + 3n$. Do $0 \le z, u \le 100$ nên $0 \le k \le 16$ và $0 \le n \le 10$.
- TH2: $z = 6k + 1$ thì $x = k + \dfrac{1}{6} + \dfrac{3u}{10} = k + \dfrac{5 + 9u}{30}$ không nguyên với mọi $u$.
- TH3: $z = 6k + 2$ thì $x = k + \dfrac{1}{3} + \dfrac{3u}{10} = k + \dfrac{10 + 9u}{30}$ không nguyên với mọi $u$.
- TH4: Nếu $z = 6k + 3$ thì khi $u = 10n + 5$ thì $x = k + \dfrac{1}{2} + \dfrac{3u}{10} = k + \dfrac{5 + 3u}{10}$ nguyên.
- TH5: $z = 6k + 4$ thì $x = k + \dfrac{2}{3} + \dfrac{3u}{10} = k + \dfrac{20 + 9u}{30}$ không nguyên với mọi $u$.
- TH6: $z = 6k + 5$ thì $x = k + \dfrac{5}{6} + \dfrac{3u}{10} = k + \dfrac{25 + 9u}{30}$ không nguyên với mọi $u$.

Vậy $x$ nguyên chỉ khi $z = 6k,\; u = 10n$ hoặc $z = 6k + 3,\; u = 10n + 5$. Cho $k, n$ là các số nguyên dương thay đổi độc lập, thỏa mãn điều kiện $0 \le x, y, z, u \le 100$ ta được tất cả 98 nghiệm.

## BÀI TẬP

Tìm nghiệm nguyên dương của các phương trình sau (xem [6], trang 201–203):

1. $x + y + z = 100 = 3x + \dfrac{1}{3}y + \dfrac{1}{20}z$.
2. $x + y + z = 100 = \dfrac{1}{3}x + \dfrac{1}{2}y + 2z$. *Đáp số:* 6 nghiệm.
3. $x + y + z + t = 100 = 2x + \dfrac{1}{2}y + \dfrac{1}{3}z + t$. *Đáp số:* $x = \dfrac{1}{2}y + \dfrac{2}{3}z$, $y$ là bội của 2 và $z$ là bội của 3. Bài toán có 304 nghiệm.
4. $x + y + z + t + u = 100 = 2x + \dfrac{1}{2}y + \dfrac{1}{3}z + \dfrac{1}{4}t + u$. *Đáp số:* $x = \dfrac{1}{2}y + \dfrac{2}{3}z + \dfrac{3}{4}t$, $y$ là bội của 2, $z$ là bội của 3, $t$ là bội của 4. Bài toán có 2676 nghiệm.

## TÀI LIỆU DẪN

1. Vũ Hữu Bình, *Phương trình nghiệm nguyên và kinh nghiệm giải*, NXB Giáo dục Việt Nam, 2011.
2. Đặng Hùng Thắng, Nguyễn Văn Ngọc, Vũ Kim Thủy (Tuyển chọn – Biên soạn), *Bài giảng số học*, NXB Giáo dục Việt Nam, 2010 (Tái bản lần thứ năm).
3. Alcuin of York's, *Propositiones ad Acuendos Juvenes* (English: Problems to Sharpen the Young).
4. Jean–Claude Martzloff, *History of Chinese Mathematics*, Springer–Verlag, Berlin, 2007.
5. Abū Kāmil, *The Book of Birds*, xem `https://pavlopoulos.wordpress.com/2016/09/11/masterpiece-conquest-the-100-birds-problem-and-arno-schmidt/`
6. Roshdi Rashed, *Abū Kāmil, Algèbre et analyse diophantienne: Édition, traduction et commentaire*, Germany, 2012.
7. L. E. Sigler, *Fibonacci's Liber Abaci: A translation into modern English of Leonardo Pisano's Book of calculation*, Springer–Verlag, New York, 2002.
8. A. Volkov, *On the origins of the Toan phap dai thanh (Great Compendium of Mathematical Methods)*. In: Yvonne Dold–Samplonius, Joseph W. Dauben, Menso Folkerts, and Benno van Dallen (eds.), *From China to Paris: 2000 years Transmission of mathematical ideas*, Stuttgart, 2002, pp. 369–410.

*(Còn nữa)*
