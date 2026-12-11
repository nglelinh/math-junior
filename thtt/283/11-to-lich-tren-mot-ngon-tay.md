---
layout: thtt_article
title: "Tờ lịch trên một ngón tay"
slug: "11-to-lich-tren-mot-ngon-tay"
section: "Toán học và Đời sống"
author: "Xuân Trung (Viện Công nghệ thông tin)"
issue: 283
month: "01"
year: 2001
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/283/11-to-lich-tren-mot-ngon-tay/
---

Bạn chỉ cần dùng một ngón tay là có thể tính được ngày $m$ tháng $t$ trong năm rơi vào thứ mấy trong tuần.

Trước hết bạn cần nhớ mã của các tháng theo bảng sau:

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Mã** | A | D | D | G | B | Đ | G | C | E | A | D | E |

Để dễ nhớ bạn chỉ cần học thuộc câu sau: *Anh Dũng Dạy Giúp Bạn Đông Giúp Cả Em Anh Dùng English.* Các chữ cái đầu của mỗi từ theo thứ tự là mã của tháng.

Sau đó bạn cần biết ngày 1 tháng 1 của năm đang tính rơi vào thứ mấy trong tuần. Thế là đủ.

Trên một ngón tay, bạn lần lượt đặt bảy chữ cái $A, B, C, D, \text{Đ}, E$ và $G$ ứng với bảy ngày trong tuần. Tại vị trí $A$ bạn đặt thứ của ngày 1/1 của năm đang xét. Với năm 2001 ta biết ngày 1/1 là thứ Hai (như hình vẽ dưới). Vậy điểm $A$ ứng với thứ Hai. Khi đó điểm $B$ ứng với thứ Ba, $C$ ứng với thứ Tư v.v... Để xác định ngày $m$ tháng $t$ rơi vào thứ mấy của năm đang xét bạn thực hiện các bước sau đây:

- **Bước 1:** Xác định mã của tháng theo bảng trên.
- **Bước 2:** Tính $m \equiv n \pmod 7$. (Lấy $m$ chia cho $7$, được số dư là $n$).
- **Bước 3:** Bắt đầu từ điểm mã của tháng trên ngón tay của mình (được xác định theo từng năm) bạn hãy đếm từ $1$ đến $n$ theo chiều kim đồng hồ. Điểm kết thúc sẽ ứng với thứ trong tuần.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-11-finger-2001.svg' | relative_url }}" alt="Sơ đồ ngón tay mã năm 2001">
  <figcaption>Mã năm 2001 (ngày 1/1/2001 là thứ Hai)</figcaption>
</figure>

**Thí dụ 1.** *Để xác định ngày 20/5/2001 rơi vào thứ mấy ta tính như sau:*
- Bước 1: Mã của tháng 5 là $B$ (ứng với từ *Bạn*).
- Bước 2: Ta có $m = 20$, $m \equiv 6 \pmod 7$, $n = 6$.
- Bước 3: Tại $B$ tính là $1$ đếm $6$ lần theo chiều kim đồng hồ. Điểm kết thúc ứng với $6$ là $G$ rơi vào chủ nhật.

Vậy ngày 20/5/2001 là chủ nhật.

Với các **năm nhuận** ta chỉ cần lưu ý tháng 2 có 29 ngày cho nên các ngày từ tháng 3 trở đi phải tính thêm một đơn vị. Như vậy kết quả tìm được theo cách tính nói trên sẽ được cộng thêm $1$ nếu tính từ tháng 3 đến tháng 12. Các kết quả của tháng giêng và hai vẫn giữ như cũ.

Với năm 2000 ngày 1/1/2000 rơi vào thứ bảy, đó là điểm $A$ trên ngón tay như hình vẽ dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-11-finger-2000.svg' | relative_url }}" alt="Sơ đồ ngón tay mã năm 2000">
  <figcaption>Mã năm 2000 (ngày 1/1/2000 là thứ Bảy)</figcaption>
</figure>

**Thí dụ 2.** *Ngày 19/5/2000 rơi vào thứ mấy?*

Mã của tháng 5 là $B$. Từ điểm $B$ coi là $1$ ta đếm đến $n = 5$ vì $19 \equiv 5 \pmod 7$, sẽ tìm được điểm kết thúc ứng với $5$ là $E$. Do năm 2000 là nhuận nên kết quả sẽ là thứ sáu.

**Thí dụ 3.** *Ngày 3/2/2000 rơi vào thứ mấy?*

Mã của tháng 2 là $D$ (ứng với từ *Dũng*). Từ điểm $D$ coi là $1$ ta đếm đến $3$ điểm kết thúc là $E$ ứng với thứ Năm.

**Giải thích:** Cách tính mã tháng ở bảng trên dựa vào nhận xét sau: với các năm không phải là nhuận thì các tháng sau đây sẽ có ngày đầu tháng rơi vào cùng một thứ và tạo thành các nhóm lệch nhau $1$ ngày tính theo môđun $7$.
- Mã A: nhóm $0 \pmod 7$ gồm $2$ tháng $1$ và $10$.
- Mã B: nhóm $1 \pmod 7$ gồm tháng $5$.
- Mã C: nhóm $2 \pmod 7$ gồm tháng $8$.
- Mã D: nhóm $3 \pmod 7$ gồm các tháng $2, 3$ và $11$.
- Mã Đ: nhóm $4 \pmod 7$ gồm tháng $6$.
- Mã E: nhóm $5 \pmod 7$ gồm $2$ tháng $9$ và $12$.
- Mã G: nhóm $6 \pmod 7$ gồm $2$ tháng $4$ và $7$.

Còn với các năm nhuận, như đã nói, do tháng 2 có 29 ngày nên kể từ tháng 3 đến tháng 12 năm nhuận ta phải cộng kết quả thêm $1$ đơn vị.

Cuối cùng, lưu ý bạn đọc rằng năm nhuận được nhận biết theo các dấu hiệu sau:
1. Nếu tận cùng là $2$ chữ số $0$ thì số năm đó phải chia hết cho $400$.
2. Nếu không tận cùng là $2$ chữ số $0$ thì phải chia hết cho $4$.

Chẳng hạn các năm 1964 và 2000 sẽ là nhuận còn năm 1990 thì không (dĩ nhiên chúng ta chỉ xác định cho những năm có tối đa $4$ chữ số).
