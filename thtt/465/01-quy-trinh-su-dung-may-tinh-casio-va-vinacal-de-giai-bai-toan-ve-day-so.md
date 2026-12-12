---
layout: thtt_article
title: "Quy trình sử dụng máy tính Casio và Vinacal để giải bài toán về dãy số"
slug: 01-quy-trinh-su-dung-may-tinh-casio-va-vinacal-de-giai-bai-toan-ve-day-so
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, TP. Hải Phòng)"
issue: 465
month: "03"
year: 2016
magazine_pages: "1–5"
pages: [3, 4, 5, 6, 7]
lang: vi
permalink: /thtt/465/01-quy-trinh-su-dung-may-tinh-casio-va-vinacal-de-giai-bai-toan-ve-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Trong chương trình bậc học THCS một số bài toán về dãy số được học sinh học từ năm lớp 6, sau đó học sinh sẽ được học tiếp tục vào các năm tiếp theo và được học tiếp tục học nâng cao ở bậc THPT. Một số bài toán về dãy số nếu chỉ sử dụng kiến thức của toán học thì học sinh không thể giải được, nhưng nếu kết hợp thêm sử dụng MTCT thì có thể tính được kết quả gần đúng. Từ kết quả các bài toán rút ra được các tính chất của dãy số.*

## DẠNG I. CHO DÃY SỐ, SỬ DỤNG MÁY TÍNH VIẾT QUY TRÌNH BẤM PHÍM LIÊN TỤC VÀ TÍNH

### A. DÃY SỐ CHỈ CÓ MỘT BIẾN

#### Bài toán 1.1
Cho dãy số $S_1 = 1$, $S_2 = 1 + \dfrac{1}{2}$, $\dots$,

$$S_n = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}, \quad n \in \mathbb{N}^*.$$

1) Viết quy trình bấm phím tính $S_n$ theo $n$;
2) Tìm $n$ nhỏ nhất để cho $S_n > 5$.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) Quy trình bấm phím:
- `0` `[SHIFT]` `[STO]` `[A]` `0` `[SHIFT]` `[STO]` `[B]` *(1)*
- `1` `[+]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` *(2)*
- `[ALPHA]` `[B]` `[+]` `1` `[÷]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[B]` *(3)*
- `[▲]` `[SHIFT]` `[COPY]` *(4)*
- `[=]` `[=]` (ứng với $n=2$), `[=]` `[=]` (ứng với $n=3$), `[=]` `[=]` (ứng với $n=4$), ..., `[=]` `[=]` (ứng với $n$) — gồm $2n - 2$ dấu bằng *(5)*.

2) $n$ nhỏ nhất bằng $83$.

*Nhận xét.* Trong bài toán 1.1 đã nêu cách xây dựng quy trình và được giải thích từng bước của quy trình như sau:
- Dòng (1) ghi nhớ các biến.
- Dòng (2) ghi nhớ các chỉ số chạy.
- Dòng (3) ghi nhớ biểu thức dãy.
- Dòng (4) tổ hợp nhóm phím để ghi vòng lặp.
- Dòng (5) là kết quả.

Trong bài toán 1.1 học sinh không thể lập được công thức tổng quát tính tổng $S_n$, và khó tính được $S_n$ (dù là gần đúng) với $n$ khá lớn. Nhưng nếu kết hợp với máy tính CASIO thì có thể tính gần đúng được $S_n$ với $n$ khá lớn. Từ bài toán 1.1 ta có bài toán 1.2.

---

#### Bài toán 1.2
Cho $U_n = 1 - \dfrac{1}{2^2} + \dfrac{2}{3^2} - \dfrac{3}{4^2} + \dots + i \cdot \dfrac{n-1}{n^2}$ ($i = 1$ nếu $n$ lẻ, $i = -1$ nếu $n$ chẵn, $n \in \mathbb{N}^*$).

1) Tính chính xác dưới dạng phân số các giá trị $U_4, U_5, U_6$;
2) Tính giá trị gần đúng các giá trị của $U_{20}, U_{25}, U_{30}$;
3) Nêu quy trình bấm phím để tính giá trị của $U_n$.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS.*

1) Kết quả: $U_4 = \dfrac{113}{144}$, $U_5 = \dfrac{3401}{3600}$, $U_6 = \dfrac{967}{1200}$.
2) Kết quả: $U_{20} \approx 0{,}8474920248$, $U_{25} \approx 0{,}8895124152$, $U_{30} \approx 0{,}8548281618$.
3) Quy trình bấm phím:
- `1` `[SHIFT]` `[STO]` `[B]` *(1)*
- `0` `[SHIFT]` `[STO]` `[A]` `[ALPHA]` `[A]` `[ALPHA]` `[=]` `1` `[+]` `[ALPHA]` `[A]` `[ALPHA]` `[:]` *(2)*
- `[ALPHA]` `[B]` `[ALPHA]` `[=]` `[ALPHA]` `[B]` `[+]` `[(]` `[(]` `[-]` `1` `[)]` `[^]` `[(]` `[ALPHA]` `[A]` `[-]` `1` `[)]` `[)]` `[×]` `[(]` `[ALPHA]` `[A]` `[-]` `1` `[)]` `[÷]` `[ALPHA]` `[A]` `[x²]` *(3)*

Bấm dấu `=` liên tiếp theo dõi số đếm $A$ ứng với giá trị $U_A$.

*Giải thích:* Dòng (1) ghi nhớ các biến; Dòng (2) ghi nhớ các chỉ số chạy; Dòng (3) ghi nhớ biểu thức dãy.

*Nhận xét.* Có thể giải bài toán 1.2 tương tự theo cách của bài toán 1.1. Tuy nhiên lời giải đưa ra quy trình sử dụng phím đỏ của máy tính để giải. Phím `[ALPHA]` `[A]`, `[ALPHA]` `[=]`, `[ALPHA]` `[:]` là các phím đỏ. Quy trình sử dụng phím đỏ gọn hơn, người học dễ nhớ hơn. Bài toán 1.2 khác với bài toán 1.1 là bài toán 1.2 tính giá trị của $U_n$ phụ thuộc vào chỉ số chẵn, chỉ số lẻ.

Trong quá trình giải bài toán 1.2, nên viết quy trình bấm phím trước, sau đó sẽ tính được các giá trị tương ứng của $U_n$ ($n = 4, 5, 6, \dots, 30$).

---

#### Bài toán 1.3
1) Viết quy trình bấm phím tính

$$A_n = \frac{1}{2}\underbrace{\sqrt{2 + \sqrt{2 + \sqrt{2 + \sqrt{2 + \dots + \sqrt{2}}}}}}_{n\text{ dấu căn}}.$$

2) Tìm các giá trị gần đúng của $A_1, A_2, A_8, A_9, A_{17}, A_{18}$.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) Quy trình bấm phím:
- `0` `[SHIFT]` `[STO]` `[A]`
- `[√]` `[(]` `2` `[+]` `[ALPHA]` `[A]` `[)]` `[SHIFT]` `[STO]` `[A]`
- `1` `[ab/c]` `2` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[B]`
- `[▲]` `[SHIFT]` `[COPY]`
- `[=]` `[=]` (ứng với $2$), `[=]` `[=]` (ứng với $3$), `[=]` `[=]` (ứng với $4$), ..., `[=]` `[=]` (ứng với $n$).

2) Bảng kết quả:

| $A_1$ | $A_2$ | $A_8$ |
|---|---|---|
| $0{,}707106781$ | $0{,}923879532$ | $0{,}999981175$ |

| $A_9$ | $A_{17}$ | $A_{18}$ |
|---|---|---|
| $0{,}999995293$ | $0{,}999999999$ | $1$ |

*Nhận xét.* Trong bài toán 1.3 học sinh không thể rút gọn được $A_n$, và do đó khó tính được $A_n$ với $n$ khá lớn. Nhưng nếu kết hợp với máy tính CASIO thì có thể tính gần đúng được $A_n$ với $n$ khá lớn. Dựa vào kết quả bài toán 1.3 ta có khi giá trị của $n$ càng lớn thì giá trị của $A_n$ tiến dần về giá trị $1$. Do đó rút ra tính chất dãy $A_n$ là dãy hội tụ về giá trị $1$.

---

### B. DÃY SỐ CÓ BIẾN KẾT HỢP VỚI CÁC CHỈ SỐ THAY ĐỔI

#### Bài toán 1.4
Cho dãy số $\{u_n\}$, biết $u_1 = 1$;

$$u_{n+1} = \left(1 + \frac{3}{n}\right)u_n + 2 - \frac{3}{n}, \quad (n \in \mathbb{N}^*).$$

1) Viết quy trình bấm phím tính giá trị $u_n$ của dãy số ($n \in \mathbb{N}^*$);
2) Tính giá trị $u_2, u_3, u_4, \dots, u_{31}$.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) Quy trình bấm phím:
- `1` `[SHIFT]` `[STO]` `[B]` `0` `[SHIFT]` `[STO]` `[A]` `1` `[+]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` `[(]` `1` `[+]` `3` `[ab/c]` `[ALPHA]` `[A]` `[)]` `[ALPHA]` `[B]` `[+]` `2` `[-]` `3` `[ab/c]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[B]` `[▲]` `[SHIFT]` `[COPY]` `[=]` `[=]` `[=]` `...` `[=]` `[=]` ($2n - 2$ dấu bằng).

2) Bảng giá trị:

| $u_2$ | $u_3$ | $u_4$ | $u_5$ | $u_6$ | $u_7$ |
|---|---|---|---|---|---|
| $3$ | $8$ | $17$ | $31$ | $51$ | $78$ |

| $u_8$ | $u_9$ | $u_{10}$ | $u_{11}$ | $u_{12}$ | $u_{13}$ |
|---|---|---|---|---|---|
| $113$ | $157$ | $211$ | $276$ | $353$ | $443$ |

| $u_{14}$ | $u_{15}$ | $u_{16}$ | $u_{17}$ | $u_{18}$ | $u_{19}$ |
|---|---|---|---|---|---|
| $547$ | $666$ | $801$ | $953$ | $1123$ | $1321$ |

| $u_{20}$ | $u_{21}$ | $u_{22}$ | $u_{23}$ | $u_{24}$ | $u_{25}$ |
|---|---|---|---|---|---|
| $1521$ | $1751$ | $2003$ | $2278$ | $2577$ | $2901$ |

| $u_{26}$ | $u_{27}$ | $u_{28}$ | $u_{29}$ | $u_{30}$ | $u_{31}$ |
|---|---|---|---|---|---|
| $3251$ | $3628$ | $4033$ | $4467$ | $4931$ | $5426$ |

*Nhận xét.* Trong bài toán 1.4 phần biến là $u_n$, phần chỉ số là $n$. Phần biến và phần chỉ số cùng thay đổi. Bài toán 1.4 đã xây dựng quy trình bấm phím tương tự như bài toán 1.1.

---

#### Bài toán 1.5 *(Đề thi HSG toàn quốc năm 2013)*
Lập quy trình bấm máy và tính giá trị của mỗi biểu thức sau:

1) $P = \sqrt[2013]{2012 + \sqrt[2012]{2011 + \dots + \sqrt[1992]{1991 + \sqrt[1991]{1990}}}}$
2) $Q = \sqrt[2013]{2012\sqrt[2012]{2011\sqrt[2011]{2010 \dots \sqrt[1992]{1991\sqrt[1991]{1990}}}}}$

**Lời giải.**

1) Sử dụng máy tính CASIO fx 570MS ta dùng lệnh:
`1989` `[SHIFT]` `[STO]` `[A]` `0` `[SHIFT]` `[STO]` `[B]` `[ALPHA]` `[A]` `[+]` `1` `[SHIFT]` `[STO]` `[A]` `[(]` `[ALPHA]` `[A]` `[+]` `1` `[)]` `[SHIFT]` `[^]` `[(]` `[ALPHA]` `[A]` `[+]` `[ALPHA]` `[B]` `[)]` `[SHIFT]` `[STO]` `[B]` `[▲]` `[SHIFT]` `[COPY]` `[=]` `[=]` `[=]` `...`

Tiếp tục ấn phím `[=]` khi nào trên màn hình hiện dòng lệnh: $A + 1 \to A$ và đồng thời trên dòng kết quả hiện lên $2012$ thì ấn tiếp một dấu `[=]` nữa ta có kết quả của biểu thức cần tính.

**Kết quả:** $P = 1{,}003786277$.

2) Sử dụng máy tính CASIO fx – 570MS ta dùng lệnh:
`1989` `[SHIFT]` `[STO]` `[A]` `1` `[SHIFT]` `[STO]` `[B]` `[ALPHA]` `[A]` `[+]` `1` `[SHIFT]` `[STO]` `[A]` `[(]` `[ALPHA]` `[A]` `[+]` `1` `[)]` `[SHIFT]` `[^]` `[(]` `[ALPHA]` `[A]` `[×]` `[ALPHA]` `[B]` `[)]` `[SHIFT]` `[STO]` `[B]` `[▲]` `[SHIFT]` `[COPY]` `[=]` `[=]` `[=]` `...`

Tiếp tục ấn dấu `[=]` khi nào trên màn hình hiện dòng lệnh: $A + 1 \to A$ và đồng thời trên dòng kết quả hiện lên $2012$ thì ấn tiếp một dấu `[=]` nữa ta có kết quả của biểu thức cần tính.

**Kết quả:** $Q = 1{,}003787915$.

*Nhận xét.* Để giải bài toán 1.5 phải đưa bài toán về việc xét dãy số, tính số hạng thứ $n$ của dãy số:
1) $S_1 = \sqrt{1}$; $S_2 = \sqrt[3]{2 + S_1}$; $S_3 = \sqrt[4]{3 + S_2}$; $\dots$; $S_n = \sqrt[n+1]{n + S_{n-1}}$ ($1990 \le n \le 2012$).
2) $S_1 = \sqrt{1}$; $S_2 = \sqrt[3]{2S_1}$; $S_3 = \sqrt[4]{3S_2}$; $\dots$; $S_n = \sqrt[n+1]{nS_{n-1}}$ ($1990 \le n \le 2012$).

Từ việc lập được dãy số, sau đó lập quy trình bấm liên tục để tính số hạng thứ $n$ của dãy số. Bài toán 1.5 đã xây dựng quy trình bấm phím đối với bài toán dãy số chứa căn thức.

---

### C. VIẾT QUY TRÌNH BẤM PHÍM KẾT HỢP NHIỀU DÃY SỐ KHÁC NHAU

#### Bài toán 1.6 *(Bài này lấy gần đúng với hai chữ số thập phân)*
Ta có bất đẳng thức sau:

$$\sqrt{n} < 1 + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{3}} + \dots + \frac{1}{\sqrt{n}} < 2\sqrt{n} \quad (n \in \mathbb{N}, n \ge 2).$$

1) Hãy viết quy trình bấm phím tính lần lượt theo thứ tự các giá trị: $\sqrt{n}$; $1 + \dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{3}} + \dots + \dfrac{1}{\sqrt{n}}$; $2\sqrt{n}$ (có thể lẫn vào đó các giá trị biến đếm).
2) Tính bộ giá trị $\sqrt{n}$; $1 + \dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{3}} + \dots + \dfrac{1}{\sqrt{n}}$; $2\sqrt{n}$ với $n$ nhận giá trị từ $1$ đến $10$.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) Quy trình bấm phím:
`0` `[SHIFT]` `[STO]` `[A]` `0` `[SHIFT]` `[STO]` `[B]` `[ALPHA]` `[A]` `[+]` `1` `[SHIFT]` `[STO]` `[A]` `[√]` `[ALPHA]` `[A]` `[=]` `[ALPHA]` `[B]` `[+]` `1` `[÷]` `[√]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[B]` `2` `[√]` `[ALPHA]` `[A]` `[=]` `[▲]` `[▲]` `[▲]` `[SHIFT]` `[COPY]` `[=][=][=][=]` ... `[=][=][=][=]` ($4n - 4$ dấu bằng).

2) **Kết quả:** $(1; 1; 2)$, $(1{,}41; 1{,}71; 2{,}82)$, $(1{,}73; 2{,}28; 3{,}46)$, $(2; 2{,}78; 4)$, $(2{,}24; 3{,}23; 4{,}47)$, $(2{,}45; 3{,}64; 4{,}90)$, $(2{,}65; 4{,}02; 5{,}29)$, $(2{,}83; 4{,}37; 5{,}66)$, $(3; 4{,}70; 6)$, $(3{,}16; 5{,}02; 6{,}32)$.

*Nhận xét.* Bài toán 1.6 gồm có ba dãy là $\sqrt{n}$; $1 + \dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{3}} + \dots + \dfrac{1}{\sqrt{n}}$; $2\sqrt{n}$. Quy trình bấm phím tương tự như bài toán 1.1, nhưng mỗi nhóm dấu `=` gồm 4 dấu bằng để chỉ $\left(\text{chỉ số};\, \sqrt{n};\, 1 + \frac{1}{\sqrt{2}} + \dots + \frac{1}{\sqrt{n}};\, 2\sqrt{n}\right)$. Từ các kết quả tính ở các bộ giá trị, ta rút ra được dự đoán $\sqrt{n} < 1 + \dfrac{1}{\sqrt{2}} + \dfrac{1}{\sqrt{3}} + \dots + \dfrac{1}{\sqrt{n}} < 2\sqrt{n}$ ($n \in \mathbb{N}, n \ge 2$).

---

#### Bài toán 1.7
Cho dãy số $U_n$ được xác định như sau: $U_1 = 1; U_2 = 3$;

$$\begin{cases} U_n = 4 U_{n-1} + 2 U_{n-2}, & \text{với } n \text{ lẻ} \\ U_n = 3 U_{n-1}, & \text{với } n \text{ chẵn} \end{cases}$$

1) Lập quy trình bấm phím tính $U_n$;
2) Tính $U_{10}; U_{11}; U_{12}; U_{13}; U_{14}$.

**Lời giải.**

1) Quy trình bấm phím:
- `1` `[SHIFT]` `[STO]` `[A]` `3` `[SHIFT]` `[STO]` `[B]` `4` `[ALPHA]` `[B]` `[+]` `2` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` *(tính $U_3$)*
- `3` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[B]` *(tính $U_4$)*
- `[▲]` `[SHIFT]` `[COPY]` `[=]` `[=]` `[=]` `...` `[=]`

2) **Kết quả:** $U_{10} = 115248$; $U_{11} = 537824$; $U_{12} = 1613472$; $U_{13} = 7529536$; $U_{14} = 22588608$.

*Nhận xét.* Bài toán 1.7 gồm hai dãy khác nhau, dãy theo chỉ số chẵn, dãy theo chỉ số lẻ. Quy trình bấm phím bài toán 1.7 tương tự như bài toán 1.1.

---

## DẠNG II. CHỨNG MINH CÔNG THỨC TRUY HỒI, VIẾT QUY TRÌNH BẤM PHÍM LIÊN TỤC CỦA DÃY SỐ ĐỂ TÍNH GIÁ TRỊ CỦA TỔNG

#### Bài toán 2.1
Cho $A_n = \dfrac{1}{2!} + \dfrac{2}{3!} + \dfrac{3}{4!} + \dfrac{4}{5!} + \dots + \dfrac{n-1}{n!}$ ($n \in \mathbb{N}, n > 1, n! = 1\cdot 2\cdot 3 \dots n$).

1) Thu gọn $A_n$;
2) Viết quy trình bấm phím liên tục để tính $A_n$;
3) Khi bấm quy trình tính, máy báo Math ERROR, khi đó $n$ bằng bao nhiêu?

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) Thu gọn $A_n$:

$$A_n = 1 - \frac{1}{2!} + \frac{1}{2!} - \frac{1}{3!} + \frac{1}{3!} - \frac{1}{4!} + \dots + \frac{1}{(n-2)!} - \frac{1}{(n-1)!} + \frac{1}{(n-1)!} - \frac{1}{n!} = 1 - \frac{1}{n!}.$$

2) Viết quy trình bấm phím liên tục để tính $A_n$:
`0` `[SHIFT]` `[STO]` `[A]` `1` `[+]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` `1` `[-]` `[(]` `1` `[÷]` `[ALPHA]` `[A]` `[SHIFT]` `[x!]` `[)]` `[=]` `[▲]` `[SHIFT]` `[COPY]` `[=][=]` ($A_2$), `[=][=]` ($A_3$), ..., `[=][=]` ($A_n$).

3) **Kết quả:** $n = 70$.

*Nhận xét.* Sử dụng kiến thức toán học rút gọn biểu thức đã cho để được biểu thức đơn giản hơn, từ đó viết quy trình bấm phím liên tục dễ dàng hơn. Sau đó bấm phím dấu `=` liên tục để tính được giá trị của $A_n$.

---

#### Bài toán 2.2
Cho dãy số

$$u_n = \frac{(5+\sqrt{7})^n - (5-\sqrt{7})^n}{2\sqrt{7}}, \quad \text{với } n = 0, 1, 2, 3, \dots$$

1) Tính $5$ số hạng đầu tiên của dãy số;
2) Chứng minh $u_{n+2} = 10 u_{n+1} - 18 u_n$;
3) Lập quy trình bấm phím liên tục tính $u_{n+2}$ trên máy tính.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) $u_0 = 0, u_1 = 1, u_2 = 10, u_3 = 82, u_4 = 640$.
2) Chứng minh: $u_{n+2} = 10 u_{n+1} - 18 u_n$.

Xét

$$\begin{aligned}
10u_{n+1} - 18u_n &= \frac{1}{2\sqrt{7}}\left[10(5+\sqrt{7})^{n+1} - 10(5-\sqrt{7})^{n+1} - 18(5+\sqrt{7})^n + 18(5-\sqrt{7})^n\right] \\
&= \frac{1}{2\sqrt{7}}\left\{(5+\sqrt{7})^n\left[10(5+\sqrt{7}) - 18\right] - (5-\sqrt{7})^n\left[10(5-\sqrt{7}) - 18\right]\right\} \\
&= \frac{1}{2\sqrt{7}}\left[(5+\sqrt{7})^n(32 + 10\sqrt{7}) - (5-\sqrt{7})^n(32 - 10\sqrt{7})\right] \\
&= \frac{1}{2\sqrt{7}}\left[(5+\sqrt{7})^{n+2} - (5-\sqrt{7})^{n+2}\right] = u_{n+2}.
\end{aligned}$$

3) Quy trình bấm phím liên tục:
- **Cách 1:** `0` `[SHIFT]` `[STO]` `[A]` `1` `[SHIFT]` `[STO]` `[B]` `[ALPHA]` `[A]` `[ALPHA]` `[=]` `10` `[ALPHA]` `[B]` `[-]` `18` `[ALPHA]` `[A]` `[ALPHA]` `[:]` `[ALPHA]` `[B]` `[ALPHA]` `[=]` `10` `[ALPHA]` `[A]` `[-]` `18` `[ALPHA]` `[B]` `[=]` ($u_3$), `[=]` ($u_4$), `[=]` ($u_5$), ..., `[=]` ($u_n$) ($n - 2$ dấu bằng).
- **Cách 2:** `0` `[SHIFT]` `[STO]` `[A]` `1` `[SHIFT]` `[STO]` `[B]` `10` `[ALPHA]` `[B]` `[-]` `18` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` `10` `[ALPHA]` `[A]` `[-]` `18` `[ALPHA]` `[B]` `[SHIFT]` `[STO]` `[B]` `[▲]` `[SHIFT]` `[COPY]` `[=]` `[=]` `[=]` `...` `[=]` ($n - 4$ dấu bằng).

*Nhận xét.* Bài toán 2.2 đã nêu hai cách xây dựng quy trình sử dụng máy tính CASIO để giải bài toán về dãy số.

---

## DẠNG III. CHO BIẾT QUY TRÌNH BẤM PHÍM TRÊN MÁY TÍNH. HÃY NÊU KẾT QUẢ BIỂU THỨC CẦN TÍNH, DÃY SỐ TỔNG QUÁT

#### Bài toán 3.1
Cho quy trình sau (trên các máy Casio, Vinacal):

`1` `[SHIFT]` `[STO]` `[A]` `0` `[SHIFT]` `[STO]` `[B]` `1` `[+]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` `[ALPHA]` `[B]` `[+]` `1` `[÷]` `2` `[^]` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[B]` `[▲]` `[SHIFT]` `[COPY]` `[=]` `[=]` `[=]` `...` `[=]` ($2n - 2$ nhóm).

1) Giá trị nhỏ nhất $A$ bằng bao nhiêu thì $B \approx 0{,}5$;
2) Quy trình này tính gì?

**Lời giải.**

1) $\min A = 35$ thì $B \approx 0{,}5$.
2) Tính tổng $\dfrac{1}{2^2} + \dfrac{1}{2^3} + \dfrac{1}{2^4} + \dots$

*Nhận xét.* Từ quy trình bấm phím trên máy tính đã có, ta tìm được kết quả bài toán, công thức thể hiện quy trình bấm phím. Là bài toán ngược lại của các bài toán 1.

---

#### Bài toán 3.2
Một quy trình máy tính viết:

`1` `[SHIFT]` `[STO]` `[A]` `5` `[ALPHA]` `[A]` `[+]` `[√]` `[(]` `24` `[ALPHA]` `[A]` `[x²]` `[-]` `8` `[SHIFT]` `[STO]` `[A]` `[=]` `[=]` `...` `[=]`

Bấm liên tiếp $1, 2, 3, \dots, n - 1$ dấu `=` để được $u_{n+1}$.

1) Tính đúng các giá trị $u_1; u_2; \dots; u_{11}$;
2) Quy trình này tính $u_n$ có công thức như thế nào?
3) Nếu máy tính hỏng phím `[SHIFT]` và phím `[ALPHA]` có thể khắc phục để tính liên tục các giá trị $u_n$ được không? Nếu được, quy trình được viết như thế nào?

**Lời giải.**

1) **Kết quả:**
   - $u_1 = 1; u_2 = 9; u_3 = 89; u_4 = 881; u_5 = 8721$;
   - $u_6 = 86329; u_7 = 854569; u_8 = 8459361$;
   - $u_9 = 83739041; u_{10} = 828931049; u_{11} = 8205571449$.
2) $u_1 = 1$, $u_{n+1} = 5u_n + \sqrt{24u_n^2 - 8}$ ($n \in \mathbb{N}^*$).
3) Quy trình mới có thể là:
   `1` `[=]` `5` `[Ans]` `[+]` `[√]` `[(]` `24` `[Ans]` `[x²]` `[-]` `8` `[=]` `[=]` `...` `[=]`

*Nhận xét.* Từ quy trình bấm phím trên máy tính đã có, ta tìm được kết quả bài toán, công thức thể hiện quy trình bấm phím. Là bài toán ngược lại của các bài toán 1. Trong trường hợp máy tính hỏng phím `[SHIFT]` và phím `[ALPHA]` ta có thể khắc phục bằng việc sử dụng các phím khác thay thế vẫn giải được bài toán.

---

## DẠNG IV. TÍNH TỔNG, TÍCH CÁC SỐ HẠNG CỦA DÃY SỐ

#### Bài toán 4.1
Cho dãy số $u_n$ được xác định như sau: $u_1 = 1; u_2 = 2$;

$$u_{n+2} = \begin{cases} \sqrt[3]{u_{n+1} \cdot u_n^2 + 2012}, & n \text{ lẻ} \\ \sqrt[3]{u_{n+1}^2 \cdot u_n + 2013}, & n \text{ chẵn} \end{cases}$$

1) Tính đúng các giá trị $u_{10}; u_{15}; u_{21}$. Gọi $S_n$ là tổng của $n$ số hạng đầu tiên của dãy $u_n$. Tính $S_{10}; S_{15}; S_{21}$ (kết quả làm tròn đến $6$ chữ số thập phân);
2) Viết quy trình bấm phím tính $S_n$.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) **Kết quả:** $u_{10} \approx 22{,}070563$; $u_{15} \approx 25{,}571101$; $u_{21} \approx 29{,}018365$; $S_{10} \approx 144{,}227692$; $S_{15} \approx 265{,}461899$; $S_{21} \approx 431{,}961988$.
2) Quy trình bấm phím liên tục:
   `1` `[SHIFT]` `[STO]` `[A]` `2` `[SHIFT]` `[STO]` `[B]` `3` `[SHIFT]` `[STO]` `[C]` `[SHIFT]` `[∛]` `[(]` `[ALPHA]` `[B]` `[ALPHA]` `[A]` `[x²]` `[+]` `2012` `[)]` `[SHIFT]` `[STO]` `[A]` `[+]` `[ALPHA]` `[C]` `[SHIFT]` `[STO]` `[C]` `[SHIFT]` `[∛]` `[(]` `[ALPHA]` `[A]` `[x²]` `[ALPHA]` `[B]` `[+]` `2013` `[)]` `[SHIFT]` `[STO]` `[B]` `[+]` `[ALPHA]` `[C]` `[SHIFT]` `[STO]` `[C]` `[▲]` `[▲]` `[▲]` `[SHIFT]` `[COPY]` `[=][=]` ($U_5, S_5$), `[=][=]` ($U_6, S_6$), ...

*Nhận xét.* Trong bài toán 4.1 đã xây dựng quy trình sử dụng máy tính CASIO để giải bài toán về dãy số. Trong bài toán 4.1 viết quy trình bấm phím tính giá trị của $U_n$ kết hợp với tính tổng $n$ số hạng đầu tiên của dãy.

---

#### Bài toán 4.2
Cho dãy số $\{u_n\}$ với $n$ là số tự nhiên khác $0$, có $u_1 = 1, u_2 = 2, u_3 = 3$ và

$$u_{n+3} = 2u_{n+2} - 3u_{n+1} + 2u_n.$$

1) Viết quy trình bấm máy tính $u_{n+3}$ rồi tính $u_{19}, u_{20}, u_{66}, u_{67}, u_{68}$;
2) Viết quy trình bấm máy để tính tổng của $20$ số hạng đầu tiên của dãy số đó.

**Lời giải.** *Sử dụng Máy tính CASIO fx – 570MS*

1) Quy trình bấm phím:
   `1` `[SHIFT]` `[STO]` `[A]` `2` `[SHIFT]` `[STO]` `[B]` `3` `[SHIFT]` `[STO]` `[C]` `2` `[ALPHA]` `[C]` `[-]` `3` `[ALPHA]` `[B]` `[+]` `2` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` `2` `[ALPHA]` `[A]` `[-]` `3` `[ALPHA]` `[C]` `[+]` `2` `[ALPHA]` `[B]` `[SHIFT]` `[STO]` `[B]` `2` `[ALPHA]` `[B]` `[-]` `3` `[ALPHA]` `[A]` `[+]` `2` `[ALPHA]` `[C]` `[SHIFT]` `[STO]` `[C]` `[▲]` `[▲]` `[SHIFT]` `[▲]` `[=]` ($u_7$), `[=]` ($u_8$), ...

   **Kết quả:** $u_{19} = 315$; $u_{20} = -142$; $u_{66} = 2777450630$; $u_{67} = -3447965925$; $u_{68} = -9002867182$.

2) Tính tổng $20$ số hạng đầu tiên của dãy ($S_{20}$):
   `1` `[SHIFT]` `[STO]` `[A]` `2` `[SHIFT]` `[STO]` `[B]` `3` `[SHIFT]` `[STO]` `[C]` `6` `[SHIFT]` `[STO]` `[D]` `2` `[ALPHA]` `[C]` `[-]` `3` `[ALPHA]` `[B]` `[+]` `2` `[ALPHA]` `[A]` `[SHIFT]` `[STO]` `[A]` `[ALPHA]` `[A]` `[+]` `[ALPHA]` `[D]` `[SHIFT]` `[STO]` `[D]` `2` `[ALPHA]` `[A]` `[-]` `3` `[ALPHA]` `[C]` `[+]` `2` `[ALPHA]` `[B]` `[SHIFT]` `[STO]` `[B]` `[ALPHA]` `[B]` `[+]` `[ALPHA]` `[D]` `[SHIFT]` `[STO]` `[D]` `2` `[ALPHA]` `[B]` `[-]` `3` `[ALPHA]` `[A]` `[+]` `2` `[ALPHA]` `[C]` `[SHIFT]` `[STO]` `[C]` `[ALPHA]` `[C]` `[+]` `[ALPHA]` `[D]` `[SHIFT]` `[STO]` `[D]` `[▲]` `[▲]` `[▲]` `[▲]` `[▲]` `[SHIFT]` `[▲]` `[=][=]` ($u_7, S_7$), `[=][=]` ($u_8, S_8$), ...

   **Kết quả:** $S_{20} = 272$.

---

## ĐỀ XUẤT CÁC BÀI TOÁN TƯƠNG TỰ

1. Cho $S_n = \dfrac{1}{2\cdot 3} + \dfrac{2}{3\cdot 4} + \dots + \dfrac{n}{(n+1)(n+2)}$, $n \in \mathbb{N}^*$.
   1) Viết quy trình bấm phím tính $S_n$;
   2) Tính chính xác $S_{10}$. Tính giá trị gần đúng với $6$ chữ số thập phân của $S_{15}$;
   3) Tìm $n$ nhỏ nhất để $S_n > 2$.

2. Cho $A_n = (7+\sqrt{48})^{2n+1} + (7-\sqrt{48})^{2n+1}$ ($n \in \mathbb{N}$). Đặt $x_1 = 7+\sqrt{48}$, $x_2 = 7-\sqrt{48}$. Viết quy trình bấm phím liên tục tính $A_n = x_1^{2n+1} + x_2^{2n+1}$.

3. Cho dãy số $U_1 = 3; U_2 = 12; U_3 = 6; U_4 = 6\sqrt{2}; \dots$ trong đó mỗi số kể từ số thứ ba bằng căn bậc hai của tích hai số đứng trước đó ($U_n = \sqrt{U_{n-1} U_{n-2}}$; $n \in \mathbb{N}, n \ge 3$).
   1) Lập quy trình bấm phím tính $U_n$ theo $U_{n-1}; U_{n-2}$.
   2) Tính $U_{15}; U_{263}; U_{30032007}$.

4. *(Đề thi HSG Toàn quốc năm 2014)* Cho dãy số: $x_1 = x_2 = 1; x_3 = 2$;
   $$x_{n+3} = x_{n+2} - \frac{2}{3}x_{n+1} + \frac{1}{2}x_n, \quad \text{với } n = 1, 2, 3, \dots$$
   Thực hiện quy trình bấm máy tính $x_n$ rồi sử dụng quy trình đó để tính $x_{15}, x_{20}, x_{25}$.

5. Cho hai số $x_1$ và $x_2$ thỏa mãn $x_1 + x_2 = 4$ và $x_1 x_2 = 1$. Đặt $S_n = x_1^n + x_2^n$ ($n \in \mathbb{N}^*$).
   1) Chứng minh rằng: $S_{n+2} = 4S_{n+1} - S_n$;
   2) Viết quy trình bấm phím liên tục tính được $S_{n+2}$ theo $S_{n+1}$ và $S_n$ ($n = 1, 2, 3, \dots$).

6. Cho dãy số $\{u_n\}$ xác định bởi: $u_1 = 2; u_{n+1} = \dfrac{1}{2}(3 + u_n)$. Tính tổng $20$ số hạng đầu tiên của dãy.
