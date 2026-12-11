---
layout: thtt_article
title: "Tam giác Heron & Thông báo"
slug: "13-tam-giac-heron"
section: "Bạn có biết?"
author: "Trần Văn Vuông (Hà Nội)"
issue: 393
month: "03"
year: 2010
magazine_pages: "30–31"
pages: "30–31"
lang: vi
permalink: /thtt/393/13-tam-giac-heron/
---

### 1. Định nghĩa tam giác Heron

Tam giác có độ dài các cạnh là ba số nguyên liên tiếp và có diện tích bằng một số nguyên là *tam giác Heron*.

Nếu gọi $a, b, c$ là độ dài các cạnh của tam giác Heron theo thứ tự tăng dần thì $a = b - 1$, $c = b + 1$, nửa chu vi và bình phương diện tích của tam giác đó lần lượt là $p = \dfrac{3b}{2}$ và

$$S^2 = 3\left(\frac{b}{2}\right)^2\left(\left(\frac{b}{2}\right)^2 - 1\right).$$

Nếu $b$ là số lẻ thì $S^2$ không thể là số nguyên. Do đó $b$ phải là số chẵn. Đặt $b = 2k$ (với $k$ là số nguyên dương) thì $p = 3k$ và $S^2 = 3k^2(k^2 - 1)$. Vì $S$ là số nguyên dương và $S^2 \;\vdots\; 3$ nên $S^2 \;\vdots\; 9$, suy ra $k^2 - 1 = 3r^2$ với $r$ là số nguyên dương. Như vậy $S = 3kr$, trong đó $k$ là nửa cạnh lớn thứ hai và $r$ là bán kính đường tròn nội tiếp của tam giác Heron.

Phương trình $k^2 - 1 = 3r^2$ là *phương trình Pell loại 1*. Phương trình này có vô số nghiệm nguyên dương $(k_n; r_n)$. Tất cả các nghiệm đó được cho bởi các công thức sau:

$$k_n = \frac{(2+\sqrt{3})^n + (2-\sqrt{3})^n}{2}, \qquad r_n = \frac{(2+\sqrt{3})^n - (2-\sqrt{3})^n}{2\sqrt{3}}.$$

Hai dãy số $(k_n)$ và $(r_n)$ còn được xác định bởi các hệ thức truy hồi sau:

$$k_1 = 2, \; k_2 = 7, \; k_{n+2} = 4k_{n+1} - k_n,$$

$$r_1 = 1, \; r_2 = 4, \; r_{n+2} = 4r_{n+1} - r_n.$$

### 2. Cạnh của tam giác Heron

Độ dài các cạnh của tam giác Heron được tính theo các công thức sau:

$$\begin{aligned}
a_n &= (2+\sqrt{3})^n + (2-\sqrt{3})^n - 1, \\
b_n &= (2+\sqrt{3})^n + (2-\sqrt{3})^n, \\
c_n &= (2+\sqrt{3})^n + (2-\sqrt{3})^n + 1.
\end{aligned}$$

Ba dãy số $(a_n), (b_n), (c_n)$ còn được xác định bởi các hệ thức truy hồi sau:

$$a_1 = 3, \; a_2 = 13, \; a_{n+2} = 4a_{n+1} - a_n + 2,$$

$$b_1 = 4, \; b_2 = 14, \; b_{n+2} = 4b_{n+1} - b_n,$$

$$c_1 = 5, \; c_2 = 15, \; c_{n+2} = 4c_{n+1} - c_n - 2.$$

*(Ghi chú: trong bản in gốc $c_2$ bị in nhầm là $13$, giá trị đúng là $15$ vì $c_2 = b_2 + 1 = 15$.)*

### 3. Diện tích của tam giác Heron

Từ phương trình $k^2 - 1 = 3r^2$ ta suy ra rằng nếu $k$ lẻ thì $r$ chẵn và nếu $r$ lẻ thì $k$ chẵn. Do đó diện tích $S = 3kr$ của tam giác Heron luôn luôn là bội của $6$.

Sử dụng các công thức tính $k_n$ và $r_n$ ta suy ra công thức tính $S_n$ như sau:

$$S_n = \frac{\sqrt{3}}{4}\left((2+\sqrt{3})^{2n} - (2-\sqrt{3})^{2n}\right).$$

Từ công thức đó suy ra hệ thức truy hồi của dãy số $(S_n)$ như sau:

$$S_1 = 6, \; S_2 = 84, \; S_{n+2} = 14S_{n+1} - S_n.$$

### 4. Bán kính đường tròn nội tiếp của tam giác Heron

Từ hệ thức truy hồi đối với bán kính đường tròn nội tiếp của tam giác Heron là $r_1 = 1, r_2 = 4, r_{n+2} = 4r_{n+1} - r_n$ ta suy ra rằng các bán kính đó đều là số nguyên và nếu sắp xếp các bán kính đó theo thứ tự tăng dần thì chúng là các số lẻ, chẵn xen kẽ nhau.

### 5. Bán kính đường tròn ngoại tiếp của tam giác Heron

Bán kính đường tròn ngoại tiếp của tam giác Heron được tính theo công thức

$$R = \frac{abc}{4S} = \frac{4k^2 - 1}{6r}.$$

Do đó bán kính này luôn luôn là số hữu tỉ.

### 6. Đường cao của tam giác Heron

Độ dài đường cao ứng với cạnh lớn thứ hai của tam giác Heron được tính theo công thức $h_b = \dfrac{2S}{b} = 3r$ nên độ dài đường cao đó luôn luôn là bội của $3$. Độ dài hai đường cao còn lại luôn luôn là số hữu tỉ không nguyên, trừ trường hợp đường cao ứng với cạnh nhỏ nhất của tam giác Heron có độ dài ba cạnh là $3; 4; 5$. Vì

$$a^2 + b^2 - c^2 = (2k-1)^2 + (2k)^2 - (2k+1)^2 = 4k(k-2) \ge 0$$

nên tam giác Heron chỉ là tam giác vuông trong trường hợp độ dài ba cạnh của nó là $3; 4; 5$. Trừ trường hợp đó ra, tam giác Heron luôn luôn có ba góc nhọn.

Gọi $H$ là chân đường cao hạ từ đỉnh $B$ xuống cạnh $AC = b = 2k$ của tam giác Heron có ba góc nhọn thì $H$ nằm giữa $A$ và $C$. Hơn nữa,

$$2k(HA - HC) = (HA + HC)(HA - HC) = HA^2 - HC^2 = (HA^2 + BH^2) - (HC^2 + BH^2) = AB^2 - BC^2 = (2k+1)^2 - (2k-1)^2 = 8k,$$

nên $HA = k + 2$, $HC = k - 2$. Khi đó độ dài các cạnh của hai tam giác vuông $ABH$ và $BCH$ đều là số nguyên dương. Ta có

$$S_{ABH} = \frac{3r(k+2)}{2} = \frac{S}{2} + 3r, \qquad S_{BCH} = \frac{3r(k-2)}{2} = \frac{S}{2} - 3r.$$

Vì $S$ là bội của $6$ và $r$ là số nguyên dương nên $S_{ABH}$ và $S_{BCH}$ đều là số nguyên dương. Do đó $ABH$ và $BCH$ là hai tam giác vuông có độ dài các cạnh và diện tích đều là số nguyên dương.

Gọi $K$ là chân đường cao hạ từ đỉnh $C$ xuống cạnh $AB = 2k + 1$ của tam giác Heron thì $K$ nằm giữa $A$ và $B$. Sử dụng các kết quả về diện tích và độ dài đường cao của tam giác Heron, ta có

$$AK = \frac{2k(k+2)}{2k+1}, \quad BK = \frac{2k^2+1}{2k+1}, \quad CK = \frac{6kr}{2k+1}.$$

Như vậy, đường cao ứng với cạnh lớn nhất của tam giác Heron luôn luôn chia tam giác Heron đó thành hai tam giác vuông có độ dài các cạnh và diện tích đều là số hữu tỉ.

Gọi $M$ là chân đường cao hạ từ đỉnh $A$ xuống cạnh $BC = 2k - 1$ của tam giác Heron thì $M$ nằm giữa $B$ và $C$, trừ trường hợp tam giác có độ dài ba cạnh là $3; 4; 5$. Sử dụng các kết quả về diện tích và độ dài đường cao của tam giác Heron, ta có

$$AM = \frac{6kr}{2k-1}, \quad BM = \frac{2k^2+1}{2k-1}, \quad CM = \frac{2k(k-2)}{2k-1}.$$

Như vậy, trừ trường hợp tam giác có độ dài ba cạnh là $3; 4; 5$, đường cao ứng với cạnh nhỏ nhất của tam giác Heron luôn luôn chia tam giác Heron đó thành hai tam giác vuông có độ dài các cạnh và diện tích đều là số hữu tỉ.

### 7. Đường trung tuyến của tam giác Heron

Tuy độ dài đường trung tuyến của tam giác Heron là căn bậc hai của số hữu tỉ nhưng đường trung tuyến đó vẫn chia tam giác Heron thành hai tam giác có diện tích là số nguyên.

### 8. Đường phân giác của tam giác Heron

Tuy độ dài đường phân giác của tam giác Heron là căn bậc hai của số hữu tỉ nhưng đường phân giác đó vẫn chia tam giác Heron thành hai tam giác có diện tích là số hữu tỉ.

## Thông báo

- Tạp chí THTT đang phát hành cuốn **TOÁN HỌC & TUỔI TRẺ TRỌN BỘ NĂM 2009**. Tất cả $12$ số tạp chí THTT trong năm được đóng thành tập bìa cứng. Đây là cách để lưu giữ tạp chí tốt nhất, có hệ thống và tiện tra cứu đối với các thư viện, các thầy cô giáo và các bạn yêu Toán. Số lượng sách có hạn, bạn muốn có trọn bộ THTT năm 2009 hãy liên hệ ngay với Tòa soạn. Giá bán lẻ $88.000$ đồng.
- Cuốn sách **TUYỂN CHỌN THEO CHUYÊN ĐỀ TOÁN HỌC & TUỔI TRẺ QUYỂN 5** sẽ ra mắt bạn đọc vào quý II năm 2010. Sách dành cho bạn trẻ yêu toán, đặc biệt cho các bạn chuẩn bị thi tốt nghiệp THPT và thi vào đại học. Trong sách trình bày các bài toán về nhị thức Newton, công thức tổ hợp, bất đẳng thức, phương pháp vectơ và phương pháp tọa độ. *(THTT)*
