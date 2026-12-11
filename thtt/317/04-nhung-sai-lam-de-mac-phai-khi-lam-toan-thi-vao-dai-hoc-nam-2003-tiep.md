---
layout: thtt_article
title: "Những sai lầm dễ mắc phải khi làm toán thi vào Đại học năm 2003 (Tiếp theo kì trước)"
slug: "04-nhung-sai-lam-de-mac-phai-khi-lam-toan-thi-vao-dai-hoc-nam-2003-tiep"
section: "Chuẩn bị thi vào đại học"
author: "Bùi Quang Trường (ĐH Xây dựng Hà Nội)"
issue: 317
month: "11"
year: 2003
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/317/04-nhung-sai-lam-de-mac-phai-khi-lam-toan-thi-vao-dai-hoc-nam-2003-tiep/
---

### V. Hình học tổng hợp

#### 5.1. Đề

*Cho hình lập phương $ABCD.A'B'C'D'$. Tính số đo của góc nhị diện $[B, A'C, D]$ (khối A).*

**Phân tích.** Nhiều thí sinh đã nhầm lẫn giữa khái niệm *góc nhị diện* và *góc giữa hai mặt phẳng*. Theo định nghĩa thì góc giữa $2$ mặt phẳng là góc (nhọn hoặc vuông) tạo bởi hai đường thẳng lần lượt vuông góc với hai mặt phẳng đó; còn góc nhị diện là góc tạo bởi hai nửa mặt phẳng có chung bờ. Vì thế số đo của góc nhị diện có thể lớn hơn $90^\circ$. Số thí sinh trên đã gắn hệ trục tọa độ vuông góc $Oxyz$ vào hình lập phương đã cho, tính được góc giữa hai mặt phẳng $(A'CB)$ và $(A'CD)$ là $60^\circ$, vì $\cos((A'CB), (A'CD)) = \dfrac{1}{2}$, từ đó kết luận số đo góc nhị diện $[B, A'C, D]$ là $60^\circ$ (?). Cách tính đúng là kẻ $BH \perp A'C$ và $DH \perp A'C$ thì số đo góc nhị diện bằng $\widehat{BHD} = 120^\circ$. Cách tốt nhất là xác định góc phẳng nhị diện tạo bởi hai mặt phẳng $(A'CB)$ và $(A'CD)$, sau đó tính số đo góc phẳng đó, cách khác là tìm $\sin$ (hoặc $\cos$) của góc tạo bởi hai mặt phẳng $(A'CB), (A'CD)$ nhưng phải xác định góc phẳng nhị diện đó là nhọn hay tù, để chọn số đo thích hợp.

#### 5.2. Đề

*Cho hai mặt phẳng $(P)$ và $(Q)$ vuông góc với nhau, có giao tuyến là đường thẳng $\Delta$. Trên $\Delta$ lấy hai điểm $A, B$ với $AB = a$. Trong mặt phẳng $(P)$ lấy điểm $C$, trong mặt phẳng $(Q)$ lấy điểm $D$ sao cho $AC, BD$ cùng vuông góc với $\Delta$ và $AC = BD = AB$. Tính bán kính mặt cầu ngoại tiếp tứ diện $ABCD$ và tính khoảng cách từ $A$ đến $\text{mp}(BCD)$ theo $a$? (khối D).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/317/figures/sai-lam-dh-2003-5-2-tu-dien.svg' | relative_url }}" alt="Hình vẽ tứ diện ABCD trong hai mặt phẳng vuông góc (P) và (Q)">
</figure>

**Phân tích.** Vì quan sát hình không kĩ, có thí sinh đã vội kết luận $BC$ là đường kính mặt cầu ngoại tiếp tứ diện $ABCD$ do có góc $\widehat{CAB} = 90^\circ$ (nhưng $D$ không thuộc mặt cầu này vì $\widehat{CBD} = 90^\circ \Rightarrow \widehat{CDB} < 90^\circ$). Lại có thí sinh cho rằng $AD$ là đường kính của mặt cầu ngoại tiếp tứ diện $ABCD$ vì $B$ nhìn $AD$ dưới một góc vuông (nhưng $C$ không thuộc mặt cầu này vì $\widehat{CAD} = 90^\circ$. Suy ra $\widehat{ACD} < 90^\circ$). Khẳng định đúng là $\widehat{CAD} = \widehat{CBD} = 90^\circ$ nên $A, B$ nằm trên mặt cầu đường kính $CD$.

Về việc tính khoảng cách từ $A$ đến $\text{mp}(BCD)$ có thí sinh đã dựng $AH \perp \text{mp}(BCD)$ và cho rằng:
$$\frac{1}{AH^2} = \frac{1}{AB^2} + \frac{1}{AC^2} + \frac{1}{AD^2} \quad (??)$$

Như vậy thí sinh đó đã ngộ nhận rằng $ABCD$ là tứ diện vuông ($AB, AC, AD$ vuông góc với nhau từng đôi một). Cách giải đúng là: kẻ $AH \perp BC$. Vì $DB \perp \text{mp}(ABC)$ nên $DB \perp AH$. Suy ra $AH \perp \text{mp}(BCD)$ mà $\triangle ABC$ vuông cân nên $AH = \dfrac{a\sqrt{2}}{2}$ *(bản in ghi $a\sqrt{2}$, thực tế $AH = \dfrac{a\sqrt{2}}{2}$)*.

### VI. Hình giải tích trong không gian

**Đề:** *Trong không gian với hệ tọa độ Đề-các vuông góc $Oxyz$ cho đường thẳng*
$$d_k : \begin{cases} x + 3ky - z + 2 = 0 \\ kx - y + z + 1 = 0 \end{cases}$$
*Tìm $k$ để đường thẳng $d_k$ vuông góc với mặt phẳng $(P): x - y - 2z + 5 = 0$ (khối D).*

**Phân tích.** Sai lầm phổ biến của các thí sinh là sau khi tìm được véctơ chỉ phương của $d_k$ là $\vec{u} = [\vec{n}_1, \vec{n}_2] = (3k - 1, -k - 1, -1 - 3k^2)$ và véctơ pháp tuyến của $\text{mp}(P)$ là $\vec{n} = (1, -1, -2)$, đã cho $\vec{u} = \vec{n}$, dẫn đến kết luận hệ sau đây vô nghiệm:
$$\begin{cases} 3k - 1 = 1 \\ -k - 1 = -1 \\ -1 - 3k^2 = -2 \end{cases}$$

Từ đó kết luận không có giá trị nào của $k$ thỏa mãn đề bài (??). Đúng ra $\vec{u}$ và $\vec{n}$ cùng phương, nghĩa là:
$$\begin{cases} 3k - 1 = 1 \cdot t \\ -k - 1 = -1 \cdot t \\ -1 - 3k^2 = -2t \end{cases}$$
đi đến kết quả đúng là $k = 1$.

Để tránh nhầm lẫn nên giải như sau:

Hai mặt phẳng $x + 3ky - z + 2 = 0$ và $kx - y + z + 1 = 0$ có các véctơ pháp tuyến tương ứng là $\vec{n}_1 = (1, 3k, -1)$ và $\vec{n}_2 = (k, -1, 1)$. Vì $d_k \perp \text{mp}(P)$, nên véctơ pháp tuyến $\vec{n} = (1, -1, -2)$ của $\text{mp}(P)$ cũng chính là véctơ chỉ phương của đường thẳng $d_k$, ta có:
$$\begin{cases} \vec{n} \perp \vec{n}_1 \\ \vec{n} \perp \vec{n}_2 \end{cases} \Leftrightarrow \begin{cases} 1 - 3k + 2 = 0 \\ k + 1 - 2 = 0 \end{cases} \Leftrightarrow k = 1.$$

*(Kì sau đăng tiếp)*
