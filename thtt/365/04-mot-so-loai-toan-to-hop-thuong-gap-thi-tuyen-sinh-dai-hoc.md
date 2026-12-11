---
layout: thtt_article
title: "Một số loại toán tổ hợp thường gặp trong kì thi tuyển sinh đại học"
slug: "04-mot-so-loai-toan-to-hop-thuong-gap-thi-tuyen-sinh-dai-hoc"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 365
month: "11"
year: 2007
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/365/04-mot-so-loai-toan-to-hop-thuong-gap-thi-tuyen-sinh-dai-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Tiếp nối bài viết *"Phương pháp giải các bài toán về tạo số"* (THTT số 324, tháng 6/2004), bài viết này hệ thống ba dạng bài toán đại số tổ hợp thường gặp trong kì thi tuyển sinh đại học.

## LOẠI 1. Chọn phần tử từ các tập hợp

**Bài toán tổng quát.** Cho tập hợp $A$ gồm $n$ phần tử và tập hợp $B$ gồm $m$ phần tử. Tính số cách chọn $p$ phần tử từ hai tập hợp trên ($p < m + n$) thỏa mãn một điều kiện cho trước.

**Cách giải chung:**
1. *Tính trực tiếp:* Chọn $k$ phần tử từ $A$ và $p - k$ phần tử từ $B$, có $S_k = C_n^k C_m^{p-k}$ cách; cho $k$ chạy qua tất cả các giá trị thỏa mãn điều kiện rồi cộng lại (áp dụng tương tự với nhiều tập hợp).
2. *Tính gián tiếp:* Lấy tổng số cách chọn tùy ý $C_{n+m}^p$ trừ đi tổng số cách chọn không thỏa mãn điều kiện (lưu ý nguyên lí bù trừ khi các trường hợp loại trừ giao nhau).

### Thí dụ 1
*Tổ một có 10 người, tổ hai có 9 người. Có bao nhiêu cách chọn một nhóm 8 người sao cho mỗi tổ có ít nhất 2 người?*

**Lời giải.** Chọn $k$ người ở tổ một và $8 - k$ người ở tổ hai ($2 \le k \le 6$), có $S_k = C_{10}^k C_9^{8-k}$ cách. Theo quy tắc cộng:

$$S = S_2 + S_3 + \cdots + S_6 = C_{10}^2 C_9^6 + C_{10}^3 C_9^5 + \cdots + C_{10}^6 C_9^2 = 74088. \quad \square$$

### Thí dụ 2
*Có 8 cuốn sách Toán, 6 cuốn sách Vật lí và 5 cuốn sách Hóa học (các cuốn sách đôi một khác nhau). Có bao nhiêu cách chọn 7 cuốn sách làm giải thưởng sao cho mỗi loại có ít nhất một cuốn?*

**Lời giải.** Tổng số cách chọn 7 trong 19 cuốn là $C_{19}^7$. Các trường hợp thiếu ít nhất một loại:
- Không có sách Toán (chọn 7 trong 11 cuốn Lí, Hóa): $C_{11}^7$.
- Không có sách Lí (chọn 7 trong 13 cuốn Hóa, Toán): $C_{13}^7$.
- Không có sách Hóa (chọn 7 trong 14 cuốn Toán, Lí): $C_{14}^7$.
- Thiếu cả Lí và Hóa (chỉ gồm sách Toán): $C_8^7$ (đã bị trừ 2 lần).

Do đó số cách chọn thỏa mãn là:

$$C_{19}^7 - C_{11}^7 - C_{13}^7 - C_{14}^7 + C_8^7 = 44918. \quad \square$$

## LOẠI 2. Sắp xếp thứ tự các vật từ một họ các vật

### Thí dụ 3
*Có 5 viên bi xanh giống nhau, 4 viên bi trắng giống nhau và 3 viên bi đỏ đôi một khác nhau. Có bao nhiêu cách xếp 12 viên bi này thành một hàng ngang?*

**Lời giải.** Nếu 12 viên bi đôi một khác nhau thì có $12!$ hoán vị. Do 5 bi xanh và 4 bi trắng giống nhau nên số cách xếp khác nhau là:

$$\frac{12!}{5!\,4!} = 166320. \quad \square$$

*Tổng quát:* Xếp $n$ vật thành hàng ngang, trong đó có $m$ vật loại $A$ giống nhau, $k$ vật loại $B$ giống nhau, $\ldots$, các vật còn lại đôi một khác nhau, thì số cách xếp là $\dfrac{n!}{m!\,k!\cdots}$.

### Thí dụ 4
*Có bao nhiêu cách xếp chỗ cho 5 học sinh nam và 3 học sinh nữ quanh một bàn tròn sao cho không có hai học sinh nữ nào ngồi cạnh nhau (hai cách xếp trùng nhau qua phép quay coi là một)?*

**Lời giải.** Cố định vị trí một học sinh nam, có $4!$ cách xếp 4 bạn nam còn lại quanh bàn tròn. Khi đó có 5 khoảng trống xen giữa các bạn nam; xếp 3 bạn nữ vào 3 trong 5 vị trí đó có $A_5^3$ cách. Vậy có $A_5^3 \cdot 4! = 1440$ cách. $\square$

## LOẠI 3. Phân chia các vật từ một họ các vật

### Thí dụ 5
*Có bao nhiêu cách chia 100 đồ vật giống nhau cho 4 người sao cho mỗi người nhận ít nhất một đồ vật?*

**Lời giải.** Xếp 100 đồ vật thành một hàng ngang tạo ra 99 khoảng trống ở giữa. Đặt 3 vạch ngăn vào 3 trong 99 khoảng trống đó ta được một cách chia thành 4 phần khác rỗng tương ứng với 4 người. Số cách chia là $C_{99}^3 = 156849$. $\square$

*Lưu ý:* Với phương trình $x_1 + x_2 + \cdots + x_n = m$:
- Số nghiệm nguyên dương ($1 \le n \le m$) là $C_{m-1}^{n-1}$.
- Số nghiệm tự nhiên ($n \ge 1$) là $C_{m+n-1}^{n-1}$.

### Thí dụ 6
*Có bao nhiêu cách chia 8 đồ vật đôi một khác nhau cho 3 người sao cho một người được 2 đồ vật và hai người còn lại mỗi người được 3 đồ vật?*

**Lời giải.** Có 3 cách chọn người nhận 2 đồ vật. Tiếp theo chọn 2 trong 8 vật cho người đó ($C_8^2$ cách), chọn 3 trong 6 vật còn lại cho người thứ nhất trong hai người kia ($C_6^3$ cách), 3 vật cuối thuộc về người còn lại. Theo quy tắc nhân, số cách chia là:

$$3 \cdot C_8^2 C_6^3 = 1680 \text{ (cách)}. \quad \square$$

*Lưu ý:* Nhiều học sinh nhầm ra $C_8^2 C_6^3$ (quên chọn người nhận 2 vật) hoặc $3!\,C_8^2 C_6^3$ (đếm lặp hoán vị hai người cùng nhận 3 vật).

## BÀI TẬP LÀM THÊM (Trắc nghiệm)

1. Phương trình $x + y + z = 100$ có bao nhiêu nghiệm tự nhiên?
   A. $C_{99}^2 = 4851$ &emsp; B. $C_{101}^2 = 5050$ &emsp; C. $C_{102}^2 = 5151$ &emsp; D. $C_{103}^2 = 5253$.
2. Chia hết 10 đồ vật đôi một khác nhau cho 2 người sao cho mỗi người nhận ít nhất 1 đồ vật. Hỏi có bao nhiêu cách chia?
   A. $C_{10}^2$ &emsp; B. $2^{10} - 1$ &emsp; C. $2^{10}$ &emsp; D. $2^{10} - 2$.
3. Có 5 cuốn sách Toán giống nhau, 7 cuốn sách Lí giống nhau và 8 cuốn sách Hóa giống nhau đem phát thưởng cho 10 học sinh, mỗi em nhận 2 cuốn khác loại. Tính số cách nhận giải thưởng của 10 học sinh trên.
   A. $1310$ &emsp; B. $2520$ &emsp; C. $417$ &emsp; D. $2085$.
4. Có 5 cuốn sách giáo khoa giống nhau và 3 cuốn sách tham khảo đôi một khác nhau đem phát thưởng cho 7 học sinh, mỗi em 1 cuốn. Tính số cách nhận giải thưởng.
   A. $336$ &emsp; B. $274$ &emsp; C. $246$ &emsp; D. $546$.
5. Có bao nhiêu cách chia 6 người thành 3 nhóm, mỗi nhóm 2 người:
   a) Phân biệt thứ tự nhóm 1, nhóm 2, nhóm 3?
      A. $C_6^2 C_4^2 = 90$ &emsp; B. $3!\,C_6^2 C_4^2 = 540$ &emsp; C. $\dfrac{C_6^2 C_4^2}{3!} = 15$ &emsp; D. $3\,C_6^2 C_4^2 = 270$.
   b) Không phân biệt thứ tự các nhóm?
      A. $C_6^2 C_4^2 = 90$ &emsp; B. $3!\,C_6^2 C_4^2 = 540$ &emsp; C. $\dfrac{C_6^2 C_4^2}{3!} = 15$ &emsp; D. $3\,C_6^2 C_4^2 = 270$.
6. Có bao nhiêu cách chia 6 đồ vật đôi một khác nhau cho 3 người sao cho mỗi người nhận ít nhất một đồ vật?
   A. $360$ &emsp; B. $495$ &emsp; C. $540$ &emsp; D. $600$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/photos/to-hop-minh-hoa.webp' | relative_url }}" alt="Tranh minh họa mục trắc nghiệm tổ hợp">
</figure>
