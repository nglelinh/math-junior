---
layout: thtt_article
title: "Sử dụng phương pháp véctơ để phát hiện một số bất đẳng thức lượng giác về tam giác"
slug: "07-su-dung-phuong-phap-vecto-bat-dang-thuc-luong-giac"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Lộc"
issue: 221
month: "11"
year: 1995
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/221/07-su-dung-phuong-phap-vecto-bat-dang-thuc-luong-giac/
---

Trong bài báo này chúng ta tìm hiểu một ứng dụng của phương pháp véctơ, đó là sử dụng các phép toán trên các véctơ để lập các bất đẳng thức lượng giác. Điều này không những giúp ích cho chúng ta tìm thấy «cội nguồn» của một số bất đẳng thức lượng giác về tam giác mà còn thấy phương pháp chung, để chứng minh đồng thời một số bất đẳng thức lượng giác, để sáng tạo ra bài toán mới.

### Bài toán cơ sở

Chứng minh rằng điều kiện cần và đủ để điểm $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$ là:

$$\overrightarrow{OA}\sin 2A + \overrightarrow{OB}\sin 2B + \overrightarrow{OC}\sin 2C = \vec{0}. \tag{1}$$

- **Điều kiện cần:** Các bạn có thể tham khảo trong cuốn sách *Toán bồi dưỡng học sinh hình học 10* (Hàn Liên Hải, Phan Huy Khải, Đào Ngọc Nam, Lê Tất Tốn, Đặng Quan Viên, Hà Nội 1994, trang 21).
- **Điều kiện đủ:** Giả sử $O_1$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Theo điều kiện cần ta có:

$$\overrightarrow{O_1A}\sin 2A + \overrightarrow{O_1B}\sin 2B + \overrightarrow{O_1C}\sin 2C = \vec{0}. \tag{2}$$

Lấy (2) trừ (1), áp dụng định lí hàm số sin và côsin cho $\triangle ABC$, ta có:

$$\overrightarrow{O_1O}\cdot \frac{2S_{ABC}}{R^2} = \vec{0}.$$

Do $\dfrac{S_{ABC}}{R^2} \neq 0$ nên $\overrightarrow{O_1O} = \vec{0}$, do đó $O \equiv O_1$, tức là $O$ thỏa mãn (1) thì $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$.

Từ hệ thức (1) dễ chứng minh được bất đẳng thức sau:

$$\bigl(\overrightarrow{OA}\sin 2A_1 + \overrightarrow{OB}\sin 2B_1 + \overrightarrow{OC}\sin 2C_1\bigr)^2 \ge 0. \tag{3}$$

Dấu đẳng thức chỉ có trong trường hợp $\triangle ABC$ đồng dạng với $\triangle A_1B_1C_1$. Sử dụng hệ thức (1) và bất đẳng thức (3) chúng ta lập được các bất đẳng thức sau:

---

### Các bất đẳng thức lượng giác suy ra

**1)** Nếu $\triangle A_1B_1C_1$ đều, nội tiếp trong đường tròn tâm $O_1$, thì $\overrightarrow{O_1A_1} + \overrightarrow{O_1B_1} + \overrightarrow{O_1C_1} = \vec{0}$. Khi đó đối với $\triangle ABC$ tùy ý nội tiếp trong đường tròn tâm $O$, theo (3):

$$(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})^2 \ge 0.$$

Từ đó ta có $3R^2 + 2R^2(\cos 2A + \cos 2B + \cos 2C) \ge 0$ hay:

$$\cos 2A + \cos 2B + \cos 2C \ge -\frac{3}{2}.$$

Dấu «$=$» xảy ra khi $\triangle ABC$ đều.

**2)** Xét $\triangle A_1B_1C_1$ có $A_1 = B_1 = 30^\circ$, $C_1 = 120^\circ$. Theo (1):

$$\overrightarrow{O_1A_1}\sin 60^\circ + \overrightarrow{O_1B_1}\sin 60^\circ + \overrightarrow{O_1C_1}\sin 240^\circ = \vec{0} \quad \text{hay} \quad \overrightarrow{O_1A_1} + \overrightarrow{O_1B_1} - \overrightarrow{O_1C_1} = \vec{0}.$$

Xét $\triangle ABC$ tùy ý nội tiếp $(O)$ thì theo (3): $(\overrightarrow{OA} + \overrightarrow{OB} - \overrightarrow{OC})^2 \ge 0$. Suy ra $3R^2 + 2R^2(\cos 2C - \cos 2A - \cos 2B) \ge 0$ hay:

$$\cos 2A + \cos 2B - \cos 2C \le \frac{3}{2}.$$

Dấu «$=$» có khi $A = B = 30^\circ$, $C = 120^\circ$.

**3)** Xét $\triangle A_1B_1C_1$ có $A_1 = 15^\circ$, $B_1 = 60^\circ$, $C_1 = 105^\circ$. Theo (1):

$$\overrightarrow{O_1A_1}\sin 30^\circ + \overrightarrow{O_1B_1}\sin 120^\circ + \overrightarrow{O_1C_1}\sin 210^\circ = \vec{0} \quad \text{hay} \quad \overrightarrow{O_1A_1} + \sqrt{3}\overrightarrow{O_1B_1} - \overrightarrow{O_1C_1} = \vec{0}.$$

Xét $\triangle ABC$ tùy ý nội tiếp $(O)$, theo (3): $(\overrightarrow{OA} + \sqrt{3}\overrightarrow{OB} - \overrightarrow{OC})^2 \ge 0$. Suy ra $5R^2 + 2\sqrt{3}R^2\cos 2C - 2R^2\cos 2B - 2\sqrt{3}R^2\cos 2A \ge 0$, hay:

$$\sqrt{3}(\cos 2A - \cos 2C) + \cos 2B \le \frac{5}{2}.$$

Dấu «$=$» xảy ra chỉ khi $A = 15^\circ$, $B = 60^\circ$, $C = 105^\circ$.

**4)** Xét $\triangle A_1B_1C_1$ có $A_1 = 45^\circ$, $B_1 = 60^\circ$, $C_1 = 75^\circ$. Theo (1): $2\overrightarrow{O_1A_1} + \sqrt{3}\overrightarrow{O_1B_1} + \overrightarrow{O_1C_1} = \vec{0}$.

Xét $\triangle ABC$ tùy ý nội tiếp $(O)$, theo (3): $(2\overrightarrow{OA} + \sqrt{3}\overrightarrow{OB} + \overrightarrow{OC})^2 \ge 0$, hay $8R^2 + 4\sqrt{3}R^2\cos 2C + 4R^2\cos 2B + 2\sqrt{3}R^2\cos 2A \ge 0$. Suy ra:

$$\sqrt{3}\cos 2A + 2\cos 2B + 2\sqrt{3}\cos 2C \ge -4.$$

Dấu «$=$» xảy ra chỉ khi $A = 45^\circ$, $B = 60^\circ$, $C = 75^\circ$.

**5)** Xét $\triangle A_1B_1C_1$ có $A_1 = B_1 = 36^\circ$, $C_1 = 108^\circ$. Theo (1):

$$(\overrightarrow{O_1A_1} + \overrightarrow{O_1B_1})\sin 72^\circ - \overrightarrow{O_1C_1}\sin 36^\circ = \vec{0} \quad \text{hay} \quad 2(\overrightarrow{O_1A_1} + \overrightarrow{O_1B_1})\cos 36^\circ - \overrightarrow{O_1C_1} = \vec{0}.$$

Do $\cos 36^\circ = \dfrac{1}{4}(\sqrt{5} + 1)$ nên $(\sqrt{5} + 1)(\overrightarrow{O_1A_1} + \overrightarrow{O_1B_1}) - 2\overrightarrow{O_1C_1} = \vec{0}$.

Xét $\triangle ABC$ tùy ý nội tiếp $(O)$, theo (3): $\bigl[(\sqrt{5} + 1)(\overrightarrow{OA} + \overrightarrow{OB}) - 2\overrightarrow{OC}\bigr]^2 \ge 0$, do đó:

$$2R^2(6 + 2\sqrt{5})(1 + \cos 2C) + 4R^2 - 4(\sqrt{5} + 1)R^2(\cos 2A + \cos 2B) \ge 0,$$

hay:

$$(\sqrt{5} + 1)(\cos 2A + \cos 2B) - (3 + \sqrt{5})\cos 2C \le 4 + \sqrt{5}.$$

Dấu «$=$» xảy ra chỉ khi $A = B = 36^\circ$, $C = 108^\circ$.
