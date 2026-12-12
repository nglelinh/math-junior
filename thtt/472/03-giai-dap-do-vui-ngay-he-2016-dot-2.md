---
layout: thtt_article
title: "Giải đáp Đố vui ngày hè 2016 (Đợt 2) & Kết quả cuộc thi Đố vui ngày hè 2016"
slug: 03-giai-dap-do-vui-ngay-he-2016-dot-2
section: "Đố vui ngày hè"
author: "Như Hoàng, Hoàng Nguyễn, Phi Phi"
issue: 472
month: "10"
year: 2016
magazine_pages: "4–5"
pages: [6, 7]
lang: vi
permalink: /thtt/472/03-giai-dap-do-vui-ngay-he-2016-dot-2/
---

## Giải đáp Đố vui ngày hè 2016 — Đợt 2

### Bài 4. Có bao nhiêu số $0$?
*Ký hiệu $n!$ là tích của $n$ số tự nhiên khác $0$ đầu tiên, nghĩa là $n! = 1 \cdot 2 \cdot 3 \cdots n$. Hỏi có bao nhiêu số $0$ đứng ở vị trí cuối của số $150!$?*

**Lời giải.** Số các số $0$ ở vị trí cuối của một số thì bằng số mũ lớn nhất của $10$ mà số này chia hết cho $10 = 2 \cdot 5$.

Số mũ của lũy thừa của $2$ chứa trong tích số của tất cả các số nguyên từ $1$ đến $150$ thì lớn hơn số mũ của lũy thừa của $5$ chứa trong tích số này. Do đó số mũ cao nhất của lũy thừa của $10$ mà tích $150!$ chia hết (số mũ này chính là số các số $0$ ở vị trí cuối của tích) thì bằng số mũ của lũy thừa của $5$ chứa trong tích.

Giữa những số từ $1$ đến $150$ có $30$ số là bội của $5$; trong $30$ số là bội của $5$ đó có $6$ số là bội của $25 = 5^2$ ($25, 50, 75, 100, 125, 150$); trong $6$ số là bội của $25$ có một số là bội của $125 = 5^3$ (là $125$).

Như vậy tổng các số mũ của lũy thừa của $5$ chứa trong tích $150! = 1 \cdot 2 \cdot 3 \cdots 150$ bằng $30 + 6 + 1 = 37$. Vì vậy có đúng $37$ số $0$ đứng ở vị trí cuối của số $150!$.

*Cách 2.* Lập luận như cách 1 đi đến khẳng định: Số mũ cao nhất của lũy thừa của $10$ mà tích $150!$ chia hết thì bằng số mũ của lũy thừa của $5$ chứa trong tích. Sử dụng công thức Polignac, ta có số mũ cao nhất của $5$ trong phân tích $150!$ ra thừa số nguyên tố là:

$$\left[\frac{150}{5}\right] + \left[\frac{150}{5^2}\right] + \left[\frac{150}{5^3}\right] + \left[\frac{150}{5^4}\right] + \cdots = \left[\frac{150}{5}\right] + \left[\frac{150}{5^2}\right] + \left[\frac{150}{5^3}\right] = 30 + 6 + 1 = 37.$$

*— NHƯ HOÀNG (Hà Nội)*

---

### Bài 5. Lập ma phương từ số $2016$
*Bạn hãy phân tích số $2016$ thành tổng của $9$ số tự nhiên liên tiếp rồi điền mỗi số hạng đó vào một ô vuông của hình vuông kích thước $3 \times 3$ ô vuông để tạo thành một ma phương bậc ba (tổng ba số mỗi hàng bằng tổng ba số mỗi cột và bằng tổng ba số mỗi đường chéo hình vuông) với $a$ (ở ô hàng 2, cột 1) là số hạng nhỏ nhất và $b$ (ở ô hàng 2, cột 3) là số hạng lớn nhất.*

**Lời giải.** Theo giả thiết có $2016 = x + (x+1) + \cdots + (x+8) = 9x + 36$, suy ra $x = 220$ và $x + 8 = 228$.

Tổng ba số của một hàng bằng $2016 : 3 = 672$. Từ đó số ở tâm hình vuông bằng $672 - (220 + 228) = 224$. Tổng hai số còn lại ở cột thứ nhất, thứ hai, thứ ba theo thứ tự bằng $452, 458, 444$. Bài toán có hai nghiệm như sau:

| | | |
| :---: | :---: | :---: |
| 225 | 226 | 221 |
| **220** | 224 | **228** |
| 227 | 222 | 223 |

và

| | | |
| :---: | :---: | :---: |
| 227 | 222 | 223 |
| **220** | 224 | **228** |
| 225 | 226 | 221 |

*Nhận xét.* Nhiều bạn chỉ nêu ra một nghiệm. Chú ý rằng trong một ma phương bậc ba nếu đổi hàng thứ nhất và ba cho nhau thì lại được ma phương.

*— HOÀNG NGUYỄN (Nghệ An)*

---

### Bài 6. Chia đôi hình tam giác
*Cho tam giác $ABC$ và điểm $E$ nằm bên trong tam giác $ABC$. Hãy tìm một điểm $G$ nằm trên cạnh của tam giác $ABC$ sao cho đường gấp khúc $AEG$ phân chia tam giác $ABC$ thành hai đa giác với diện tích bằng nhau.*

**Lời giải.** Gọi $D, M, N$ theo thứ tự là trung điểm của $BC, AB, AC$. Xét các trường hợp sau:

1. Điểm $E$ nằm trên đoạn $AD$ thì điểm $G$ trùng với điểm $D$.
2. Điểm $E$ nằm trên đoạn $MD$ thì $S_{AEC} = S_{ADC} = \dfrac{1}{2} S_{ABC}$ (đáy chung là $AC$, chiều cao bằng nhau), lúc đó điểm $G$ trùng với điểm $C$. Xét tương tự khi điểm $E$ nằm trên đoạn $ND$, khi đó điểm $G$ trùng với điểm $B$.
3. Điểm $E$ nằm trong tam giác $BMD$, giả sử đoạn $AE$ cắt đoạn $MD$ tại điểm $K$ (hình 1). Nối $EC$. Kẻ $KG \parallel EC$ và cắt $AC$ tại $G$ thì $S_{KEG} = S_{KCG}$ (đáy chung là $KG$, chiều cao bằng nhau), từ đó $S_{AEG} = S_{AKG} + S_{KEG} = S_{AKG} + S_{KCG} = S_{AKC} = \dfrac{1}{2} S_{ABC}$. Xét tương tự khi điểm $E$ nằm trong tam giác $CND$, khi đó điểm $G$ thuộc cạnh $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/do-vui-bai6-hinh-1.svg' | relative_url }}" alt="Hình 1 — Trường hợp E nằm trong tam giác BMD">
  <figcaption>Hình 1</figcaption>
</figure>

4. Điểm $E$ nằm trong tam giác $AMD$ (hình 2). Nối $ED$. Kẻ $AG \parallel ED$ và cắt $DC$ tại $G$ thì $S_{AEG} = S_{ADG}$ (đáy chung là $AG$, chiều cao bằng nhau), từ đó $S_{AEGC} = S_{AEG} + S_{AGC} = S_{ADG} + S_{AGC} = S_{ADC} = \dfrac{1}{2} S_{ABC}$. Xét tương tự khi điểm $E$ nằm trong tam giác $AND$, khi đó điểm $G$ thuộc đoạn $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/do-vui-bai6-hinh-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp E nằm trong tam giác AMD">
  <figcaption>Hình 2</figcaption>
</figure>

*Nhận xét.* Nhiều bạn không xét đầy đủ các vị trí của điểm $E$.

*— PHI PHI (Hà Nội)*

---

## Kết quả cuộc thi Đố vui ngày hè 2016

- **Giải Nhất (1 giải):** Đàm Ngọc Hiếu (8H, THCS Trần Hưng Đạo, Đông Hòa, Phú Yên).
- **Giải Nhì (2 giải):** Trương Nhật Nguyên Bảo (10/1) và Nguyễn Huy Hải (11/1), THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam.
- **Giải Ba (5 giải):** Châu Minh Khánh (Vĩnh Long), Nguyễn Phùng Thái Cường (Nghệ An), Nguyễn Thanh Trung (Bà Rịa – Vũng Tàu), Cao Ngọc Toàn (Thừa Thiên Huế), Đoàn Thị Nhài (Nam Định).
- **Giải Khuyến khích (12 giải):** 12 bạn đọc đến từ Nghệ An, Phú Yên, Long An, Vĩnh Long, Kon Tum, Bắc Ninh, Bình Định, Hà Nội và Hà Tĩnh.
