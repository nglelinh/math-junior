---
layout: thtt_article
title: "Các thuật toán biến đổi tâm tỉ cự trong hình học phẳng"
slug: "09-cac-thuat-toan-bien-doi-tam-ti-cu-trong-hinh-hoc-phang"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Nguyễn Minh Hà (GV THPT chuyên ĐHSP Hà Nội)"
issue: 403
month: "01"
year: 2011
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/403/09-cac-thuat-toan-bien-doi-tam-ti-cu-trong-hinh-hoc-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

*Trong hình học phẳng, tâm tỉ cự không chỉ là một khái niệm đẹp mà còn là một công cụ đầy hiệu lực trong việc giải các bài toán khó. Tuy nhiên, cho đến nay chúng ta vẫn chưa có một thuật toán tốt để có thể giải quyết nhanh chóng những bài toán liên quan tới khái niệm tâm tỉ cự. Vì lẽ đó, bài báo này xin giới thiệu với bạn đọc những thuật toán như vậy, gọi là những thuật toán biến đổi tâm tỉ cự trong hình học phẳng.*

### I. CÁC ĐỊNH NGHĨA VÀ KÍ HIỆU

#### 1. Chất điểm

Kí hiệu $\mathbb{P}$ là tập hợp các điểm trên mặt phẳng, $\mathbb{R}$ là tập hợp các số thực. Tích Descartes $\mathbb{P} \times \mathbb{R}$ được gọi là tập hợp các chất điểm trên mặt phẳng. Thông thường mỗi chất điểm được viết dưới dạng $(A, a)$ và $A, a$ theo thứ tự được gọi là toạ độ thứ nhất, toạ độ thứ hai của $(A, a)$. Tuy nhiên, để thuận lợi cho việc làm toán, trong bài báo này, thay cho cách viết $(A, a)$ ta viết $\dfrac{A}{a}$; thay cho cách gọi $A$ là toạ độ thứ nhất của $(A, a)$ và $a$ là toạ độ thứ hai của $(A, a)$, ta gọi $A$ là *phần hình* của $\dfrac{A}{a}$ và $a$ là *phần số* của $\dfrac{A}{a}$.

#### 2. Hai chất điểm bằng nhau, trùng nhau

*Hai chất điểm được gọi là bằng nhau nếu phần hình của chúng trùng nhau và phần số của chúng bằng nhau.*

Để biểu thị các chất điểm $\dfrac{A}{a}$ và $\dfrac{B}{b}$ bằng nhau, ta viết $\dfrac{A}{a} = \dfrac{B}{b}$.

*Hai chất điểm được gọi là trùng nhau nếu phần hình của chúng trùng nhau.*

Để biểu thị các chất điểm $\dfrac{A}{a}$ và $\dfrac{B}{b}$ trùng nhau, ta viết $\dfrac{A}{a} \equiv \dfrac{B}{b}$.

Đương nhiên, nếu $\dfrac{A}{a} = \dfrac{B}{b}$ thì $\dfrac{A}{a} \equiv \dfrac{B}{b}$.

Để tránh nhầm lẫn, xin lưu ý rằng trong bài báo này có tới bốn quan hệ bằng nhau:
- Quan hệ bằng nhau trong $\mathbb{R}$, kí hiệu là $=$.
- Quan hệ bằng nhau trong $\mathbb{P}$, kí hiệu là $\equiv$. Theo thói quen, trong $\mathbb{P}$, thuật ngữ "bằng nhau" được thay bằng thuật ngữ "trùng nhau".
- Quan hệ bằng nhau trong $\mathbb{P} \times \mathbb{R}$, kí hiệu là $=$.
- Quan hệ bằng nhau trong $V[\mathbb{P}]$ (tập hợp các vectơ trên $\mathbb{P}$), kí hiệu là $=$.

#### 3. Hệ chất điểm, tâm tỉ cự của hệ chất điểm

Tập hợp các chất điểm $\left\{\dfrac{A_1}{a_1}, \dfrac{A_2}{a_2}, \ldots, \dfrac{A_n}{a_n}\right\}$ được gọi là *hệ chất điểm* nếu $\displaystyle\sum_{1 \le i \le n} a_i \ne 0$.

Để cho đơn giản, thay cho cách viết $\left\{\dfrac{A_1}{a_1}, \dfrac{A_2}{a_2}, \ldots, \dfrac{A_n}{a_n}\right\}$ ta viết $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$.

Kết quả sau đây là quen thuộc:

*Nếu $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$ là hệ các chất điểm thì tồn tại duy nhất điểm $O$ sao cho $\displaystyle\sum_{1 \le i \le n} a_i \overrightarrow{OA_i} = \vec{0}$.*

Điểm $O$ trong đẳng thức trên được kí hiệu là $\left[\dfrac{A_1}{a_1}, \dfrac{A_2}{a_2}, \ldots, \dfrac{A_n}{a_n}\right]$, hay đơn giản hơn $\left[\dfrac{A_i}{a_i}\right]_{1 \le i \le n}$.

Nhờ kết quả quan trọng trên, ta có định nghĩa sau:

*Tâm tỉ cự của hệ chất điểm $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$ là một chất điểm có phần hình là $\left[\dfrac{A_i}{a_i}\right]_{1 \le i \le n}$ và phần số là $\displaystyle\sum_{1 \le i \le n} a_i$.*

Khi $a_1 = a_2 = \cdots = a_n$, điểm $\left[\dfrac{A_i}{a_i}\right]_{1 \le i \le n}$ được gọi là *trọng tâm* của hệ chất điểm $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$.

Để cho đơn giản, khi không có sự nhầm lẫn, thay cho kí hiệu $\dfrac{\left[\dfrac{A_i}{a_i}\right]_{1 \le i \le n}}{\displaystyle\sum_{1 \le i \le n} a_i}$ ta dùng kí hiệu $\left[\dfrac{A_i}{a_i}\right]_{1 \le i \le n}$ để chỉ tâm tỉ cự của hệ chất điểm $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$. Quy ước trên rất có lợi khi giải các bài toán liên quan tới khái niệm tâm tỉ cự.

---

### II. CÁC THUẬT TOÁN BIẾN ĐỔI TÂM TỈ CỰ

Các định lí sau đây cho ta các thuật toán biến đổi tâm tỉ cự trong hình học phẳng.

**Định lí 1.** Nếu $\{\sigma(1), \sigma(2), \ldots, \sigma(n)\}$ là một hoán vị của $\{1, 2, \ldots, n\}$ thì

$$\left[\frac{A_{\sigma(i)}}{a_{\sigma(i)}}\right]_{1 \le i \le n} = \left[\frac{A_i}{a_i}\right]_{1 \le i \le n}.$$

*Chú ý.* Thuật toán trên được gọi là *thuật toán giao hoán*.

**Định lí 2.** Với mọi $k \ne 0$ thì

$$\left[\frac{A_i}{k a_i}\right]_{1 \le i \le n} \equiv \left[\frac{A_i}{a_i}\right]_{1 \le i \le n}.$$

**Định lí 3.** Với mọi $A$ thì $A \equiv \left[\dfrac{A}{a_i}\right]_{1 \le i \le n}$.

**Định lí 4.** $A \equiv \left[\dfrac{A_1}{a_1}, \dfrac{A_2}{a_2}, \ldots, \dfrac{A_n}{a_n}\right]$ khi và chỉ khi $A \equiv \left[\dfrac{A_1}{a_1}, \dfrac{A_2}{a_2}, \ldots, \dfrac{A_n}{a_n}, \dfrac{A}{a}\right]$.

**Định lí 5.** Nếu $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$ là hệ chất điểm và $\left\{\dfrac{B}{b_i}\right\}_{1 \le i \le m}$ là tập hợp chất điểm thoả mãn $\displaystyle\sum_{1 \le i \le m} b_i = 0$ thì

$$\left[\frac{A_i}{a_i}\right]_{1 \le i \le n} = \left[\frac{A_1}{a_1}, \frac{A_2}{a_2}, \ldots, \frac{A_n}{a_n}, \frac{B}{b_1}, \frac{B}{b_2}, \ldots, \frac{B}{b_m}\right].$$

**Định lí 6.** Nếu hai hệ chất điểm $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$ và $\left\{\dfrac{B_i}{b_i}\right\}_{1 \le i \le m}$ thoả mãn $\displaystyle\sum_{1 \le i \le n} a_i + \sum_{1 \le i \le m} b_i \ne 0$ thì

$$\left[\frac{A_1}{a_1}, \frac{A_2}{a_2}, \ldots, \frac{A_n}{a_n}, \frac{B_1}{b_1}, \frac{B_2}{b_2}, \ldots, \frac{B_m}{b_m}\right] = \left[\left[\frac{A_1}{a_1}, \frac{A_2}{a_2}, \ldots, \frac{A_n}{a_n}\right], \left[\frac{B_1}{b_1}, \frac{B_2}{b_2}, \ldots, \frac{B_m}{b_m}\right]\right].$$

*Chú ý.* Thuật toán trên được gọi là *thuật toán kết hợp*.

**Định lí 7.** Nếu $\left\{\dfrac{A_i}{a_i}\right\}_{1 \le i \le n}$ và $\left\{\dfrac{B_i}{b_i}\right\}_{1 \le i \le m}$ là hai hệ chất điểm và $\left\{\dfrac{C_i}{c_i}\right\}_{1 \le i \le p}$ là tập hợp các chất điểm sao cho $\displaystyle\sum_{1 \le i \le n} a_i + \sum_{1 \le i \le p} c_i = \sum_{1 \le i \le m} b_i + \sum_{1 \le i \le p} c_i \ne 0$ thì

$$\left[\frac{A_1}{a_1}, \frac{A_2}{a_2}, \ldots, \frac{A_n}{a_n}\right] = \left[\frac{B_1}{b_1}, \frac{B_2}{b_2}, \ldots, \frac{B_m}{b_m}\right]$$

khi và chỉ khi

$$\left[\frac{A_1}{a_1}, \frac{A_2}{a_2}, \ldots, \frac{A_n}{a_n}, \frac{C_1}{c_1}, \frac{C_2}{c_2}, \ldots, \frac{C_p}{c_p}\right] = \left[\frac{B_1}{b_1}, \frac{B_2}{b_2}, \ldots, \frac{B_m}{b_m}, \frac{C_1}{c_1}, \frac{C_2}{c_2}, \ldots, \frac{C_p}{c_p}\right].$$

**Định lí 8.** Nếu $O \equiv \left[\dfrac{A_1}{a_1}, \dfrac{A_2}{a_2}, \ldots, \dfrac{A_n}{a_n}\right]$ và $f$ hoặc là phép chiếu song song hoặc là phép dời hình hoặc là phép đồng dạng thì

$$f(O) \equiv \left[\frac{f(A_1)}{a_1}, \frac{f(A_2)}{a_2}, \ldots, \frac{f(A_n)}{a_n}\right].$$

Phép chứng minh các định lí trên là đơn giản, xin không trình bày ở đây.

---

### III. CÁC KẾT QUẢ CƠ BẢN

Các định lí sau được coi là các kết quả cơ bản mà người làm toán cần biết khi giải những bài toán liên quan tới khái niệm tâm tỉ cự.

**Định lí 9.** Điểm $M$ chia đoạn $AB$ theo tỉ số $-\dfrac{\beta}{\alpha}$ khi và chỉ khi $M \equiv \left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}\right]$.

*Hệ quả.* Điểm $M$ là trung điểm của đoạn $AB$ khi và chỉ khi $M \equiv \left[\dfrac{A}{\alpha}, \dfrac{B}{\alpha}\right]$.

**Định lí 10.** Cho tam giác $ABC$. Với mọi điểm $M$, ta có

$$M \equiv \left[\frac{A}{S[MBC]}, \frac{B}{S[MCA]}, \frac{C}{S[MAB]}\right].$$

*Chú ý.* Kí hiệu $S[XYZ]$ chỉ diện tích đại số của tam giác $XYZ$.

- *Hệ quả 1.* Điểm $M$ thuộc miền tam giác $ABC$ khi và chỉ khi tồn tại các số dương $\alpha, \beta, \gamma$ sao cho $M \equiv \left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$.
- *Hệ quả 2.* Điểm $M$ là trọng tâm của tam giác $ABC$ khi và chỉ khi $M \equiv \left[\dfrac{A}{\alpha}, \dfrac{B}{\alpha}, \dfrac{C}{\alpha}\right]$.
- *Hệ quả 3.* Tứ giác $BAMC$ là hình bình hành khi và chỉ khi $M \equiv \left[\dfrac{A}{-\alpha}, \dfrac{B}{\alpha}, \dfrac{C}{\alpha}\right]$.
- *Hệ quả 4.* Điểm $I$ là tâm đường tròn nội tiếp của tam giác $ABC$ khi và chỉ khi $I \equiv \left[\dfrac{A}{a}, \dfrac{B}{b}, \dfrac{C}{c}\right]$.
- *Hệ quả 5.* Điểm $I_a$ là tâm đường tròn bàng tiếp đối diện với đỉnh $A$ của tam giác $ABC$ khi và chỉ khi $I_a \equiv \left[\dfrac{A}{-a}, \dfrac{B}{b}, \dfrac{C}{c}\right]$.
- *Hệ quả 6.* Điểm $O$ là tâm đường tròn ngoại tiếp của tam giác $ABC$ khi và chỉ khi
  $$O \equiv \left[\frac{A}{\sin 2A}, \frac{B}{\sin 2B}, \frac{C}{\sin 2C}\right].$$
- *Hệ quả 7.* Điểm $H$ là trực tâm của tam giác không vuông $ABC$ khi và chỉ khi
  $$H \equiv \left[\frac{A}{\tan A}, \frac{B}{\tan B}, \frac{C}{\tan C}\right].$$

**Định lí 11.** Nếu các điểm $M, N, P$ theo thứ tự thuộc các đường thẳng $BC, CA, AB$ và khác $A, B, C$ thì $AM, BN, CP$ đồng quy tại điểm $\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$ khi và chỉ khi $\alpha + \beta + \gamma \ne 0$ và

$$M \equiv \left[\frac{B}{\beta}, \frac{C}{\gamma}\right]; \qquad N \equiv \left[\frac{C}{\gamma}, \frac{A}{\alpha}\right]; \qquad P \equiv \left[\frac{A}{\alpha}, \frac{B}{\beta}\right].$$

*Chú ý.* Định lí trên được gọi là *định lí Ceva dạng vectơ*.

Phép chứng minh các định lí trên là đơn giản, xin không trình bày ở đây.

*(Kì sau đăng tiếp)*

---

### SÁCH MỚI

Tạp chí TH&TT phát hành cuốn **ĐÓNG TẬP TOÁN HỌC & TUỔI TRẺ NĂM 2010**. Tất cả 12 số Tạp chí TH&TT trong năm được đóng thành tập bìa cứng, mạ chữ vàng. Đây là cách để lưu giữ tạp chí tốt nhất, có hệ thống và tiện tra cứu đối với các thư viện, các thầy cô giáo và các bạn yêu Toán. Số lượng sách có hạn, bạn muốn có trọn bộ TH&TT năm 2010 hãy liên hệ ngay với Tòa soạn. *(Giá bán lẻ 99.000 đồng)*. — *TH&TT*
