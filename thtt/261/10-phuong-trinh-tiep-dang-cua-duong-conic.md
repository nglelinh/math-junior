---
layout: thtt_article
title: "Phương trình tiếp dạng của đường cônic"
slug: "10-phuong-trinh-tiep-dang-cua-duong-conic"
section: "Tìm hiểu sâu toán học phổ thông"
author: "Nguyễn Thúc Hào (Hà Nội)"
issue: 261
month: "03"
year: 1999
magazine_pages: "16–17"
pages: "16–17"
lang: vi
permalink: /thtt/261/10-phuong-trinh-tiep-dang-cua-duong-conic/
---

### 1. Khái niệm phương trình tiếp dạng
Trong mặt phẳng tọa độ Đềcác $Oxy$, người ta xác định một đường $(\Gamma)$ bằng phương trình dạng:
$$(\Gamma):\quad f(x, y) = 0.$$
Đó là điều kiện cần và đủ để cho điểm $(x, y)$ thuộc $(\Gamma)$.

Trong bài này ta xét điều kiện cần và đủ để cho đường thẳng:
$$(\Delta):\quad ux + vy + w = 0$$
tiếp xúc với $(\Gamma)$ trong đó $(\Gamma)$ là một đường cônic. Điều kiện đó biểu thị bởi phương trình:
$$\varphi(u, v, w) = 0$$
và gọi là **phương trình tiếp dạng** của đường $(\Gamma)$.

Vì đường thẳng $(\Delta)$ không thay đổi nếu ta nhân $u, v, w$ với cùng một số khác $0$ nên phương trình tiếp dạng có tính thuần nhất (đẳng cấp) đối với $u, v, w$.

### 2. Phương trình tiếp dạng của đường cônic có tâm
Cho phương trình dạng:
$$(\Gamma):\quad \alpha x^2 + \beta y^2 = 1. \tag{1}$$

Nó biểu diễn:
- Một đường **elip** nếu $\alpha = \dfrac{1}{a^2},\ \beta = \dfrac{1}{b^2} \Rightarrow \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ $(2)$;
- Một đường **tròn** nếu $\alpha = \beta = \dfrac{1}{R^2} \Rightarrow x^2 + y^2 = R^2$ $(3)$;
- Một đường **hypebol** nếu $\alpha = \dfrac{1}{a^2},\ \beta = -\dfrac{1}{b^2} \Rightarrow \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ $(4)$.

Trong phương trình:
$$(\Delta):\quad ux + vy + w = 0 \tag{5}$$
hai hệ số $u, v$ không thể đồng thời bằng $0$. Giả sử $v \ne 0$, ta rút ra:
$$y = -\frac{ux + w}{v}. \tag{6}$$

Để tìm giao điểm của đường thẳng với cônic, ta thay giá trị của $y$ theo $(6)$ vào phương trình $(1)$ được phương trình bậc 2:
$$(\alpha v^2 + \beta u^2)x^2 + 2\beta uw x + \beta w^2 - v^2 = 0.$$

Nghiệm của phương trình này phải là một nghiệm kép để $(\Delta)$ là tiếp tuyến của $(\Gamma)$, tức là phải có điều kiện (cần và đủ):
$$(\beta uw)^2 - (\alpha v^2 + \beta u^2)(\beta w^2 - v^2) = 0 \Leftrightarrow \alpha v^2 + \beta u^2 - \alpha\beta w^2 = 0 \Leftrightarrow \frac{u^2}{\alpha} + \frac{v^2}{\beta} = w^2. \tag{7}$$

Đó là phương trình tiếp dạng của đường cônic $(1)$.
- Với **đường tròn** $(3)$ thì phương trình tiếp dạng $(7)$ là:
  $$R^2(u^2 + v^2) = w^2. \tag{8}$$
- Với **elip** $(2)$ thì phương trình tiếp dạng $(7)$ là:
  $$a^2 u^2 + b^2 v^2 = w^2. \tag{9}$$
- Còn đường **hypebol** $(4)$ có phương trình tiếp dạng $(7)$ là:
  $$a^2 u^2 - b^2 v^2 = w^2. \tag{10}$$

### 3. Phương trình tiếp dạng của parabol
Cho đường parabol:
$$(\Gamma):\quad y^2 = 2px \tag{11}$$
và đường thẳng $(\Delta): ux + vy + w = 0$.

Tương tự như trên thay $y$ theo $(6)$ vào phương trình $(11)$ của parabol ta được:
$$u^2 x^2 + 2(uw - pv^2)x + w^2 = 0.$$

Để $(\Delta)$ tiếp xúc với $(P)$ điều kiện cần và đủ là:
$$(uw - pv^2)^2 - u^2 w^2 = 0 \Leftrightarrow pv^2 = 2uw. \tag{7'}$$

Đó là phương trình tiếp dạng của đường parabol $(11)$.

Tóm tắt kết quả của hai phần trên ta có bảng sau đây:

| Đường cônic | Phương trình đường cônic | Phương trình tiếp dạng |
|---|---|---|
| **Đường tròn** | $x^2 + y^2 = R^2$ | $R^2(u^2 + v^2) = w^2$ |
| **Elip** | $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ | $a^2 u^2 + b^2 v^2 = w^2$ |
| **Hypebol** | $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ | $a^2 u^2 - b^2 v^2 = w^2$ |
| **Parabol** | $y^2 = 2px$ | $pv^2 = 2uw$ |

### 4. Ứng dụng
Chúng ta sẽ dùng phương trình tiếp dạng của cônic để giải bài toán *"chứng minh một họ đường thẳng luôn luôn tiếp xúc với một cônic cố định"* do tác giả Trần Xuân Bang nêu ra trong số 3/1996 của báo Toán học và Tuổi trẻ.

Khi một họ đường thẳng $\Delta$ luôn tiếp xúc một đường cong $\Gamma$, người ta gọi $\Gamma$ là **bao hình** của họ $\Delta$.

#### Bài toán 1
Chứng minh họ đường thẳng:
$$\Delta(\lambda):\quad x\cos\lambda - y\sin\lambda + 1 = 0 \tag{12}$$
luôn luôn tiếp xúc với một đường tròn cố định.

**Giải.** Ta sẽ xác định đường tròn bằng phương trình tiếp dạng. Theo $(12)$ và $(5)$ ta có:
$$\frac{\cos\lambda}{u} = \frac{-\sin\lambda}{v} = \frac{1}{w} \Rightarrow \frac{\cos^2\lambda}{u^2} = \frac{\sin^2\lambda}{v^2} = \frac{1}{w^2} \Rightarrow u^2 + v^2 = w^2. \tag{15}$$

Ta nhận ra ngay đó là phương trình tiếp dạng $(8)$ của đường tròn $(3)$ dạng $x^2 + y^2 = 1$ với $R = 1$.

#### Bài toán 2
Cho họ đường thẳng:
$$\Delta(m):\quad (4 - m^2)x - 6my + 3(4 + m^2) = 0. \tag{13}$$
Chứng minh các đường thẳng của họ đều tiếp xúc với một cônic cố định.

**Giải.** Theo $(13)$ và $(5)$ ta có:
$$\frac{4 - m^2}{u} = \frac{-6m}{v} = \frac{3(4 + m^2)}{w}.$$

Nhân tử số và mẫu số của tỉ số đầu với $3$ được:
$$\frac{3(4 - m^2)}{3u} = \frac{3(4 + m^2)}{w} = -\frac{6m}{v}. \tag{14}$$

Với 2 tỉ số đầu của $(14)$ ta cộng hai tử số với nhau và hai mẫu số với nhau được:
$$\frac{24}{3u + w} = -\frac{6m}{v} \Rightarrow m = \frac{-4v}{3u + w}. \tag{15}$$

Cũng với hai tỉ số đầu của $(14)$, ta trừ hai tử số với nhau và hai mẫu số với nhau được:
$$\frac{-6m^2}{3u - w} = -\frac{6m}{v} \Rightarrow m = \frac{3u - w}{v} \quad \text{với } m \ne 0. \tag{16}$$

Từ $(15)$ và $(16)$, ta suy ra:
$$\frac{-4v}{3u + w} = \frac{3u - w}{v} \Rightarrow -4v^2 = 9u^2 - w^2 \Leftrightarrow 9u^2 + 4v^2 = w^2.$$

Đây là phương trình tiếp dạng $(9)$ của đường elip $(2)$ dạng:
$$\frac{x^2}{9} + \frac{y^2}{4} = 1.$$
Với $m = 0$ thì $(13)$ trở thành $x = -3$ cũng tiếp xúc với elip trên.

#### Bài toán 3
Chứng minh họ đường thẳng:
$$\Delta(m):\quad 4x - 2my + m^2 = 0 \tag{17}$$
luôn tiếp xúc với một cônic cố định.

**Giải.** Từ $(17)$ và $(5)$ ta có:
$$\frac{4}{u} = \frac{-2m}{v} = \frac{m^2}{w}.$$

Giải hệ phương trình này được:
$$\frac{v}{u} = \frac{w}{v} \Rightarrow v^2 = uw. \tag{18}$$

Phương trình tiếp dạng của parabol $y^2 = 2px$ là $pv^2 = 2uw$. So sánh với $(18)$ thấy $p = 2$, vậy ở đây ta có đường parabol $y^2 = 4x$ luôn tiếp xúc với họ đường thẳng $(17)$.
