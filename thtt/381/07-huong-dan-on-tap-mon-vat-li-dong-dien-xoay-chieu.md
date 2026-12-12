---
layout: thtt_article
title: "Hướng dẫn ôn tập môn Vật lí thi tuyển sinh Đại học, Cao đẳng năm 2009 — Chủ đề: Dòng điện xoay chiều"
slug: "07-huong-dan-on-tap-mon-vat-li-dong-dien-xoay-chieu"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Văn Thuận (GV trường ĐHSP Hà Nội)"
issue: 381
month: "03"
year: 2009
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/381/07-huong-dan-on-tap-mon-vat-li-dong-dien-xoay-chieu/
---

Trong cấu trúc đề thi tuyển sinh Đại học – Cao đẳng năm 2009 của Bộ Giáo dục và Đào tạo về môn Vật lí, phần chung cho tất cả thí sinh về chủ đề **Dòng điện xoay chiều** gồm 9 câu trắc nghiệm. Nội dung kiến thức bao gồm: đại cương dòng điện xoay chiều; đoạn mạch $R, L, C$ mắc nối tiếp; cộng hưởng điện; công suất và hệ số công suất; máy biến áp; truyền tải điện năng; máy phát điện xoay chiều; động cơ không đồng bộ ba pha.

### Một số thí dụ minh họa

#### Thí dụ 1

*Dòng điện chạy qua một đoạn mạch có biểu thức $i = I_0 \sin 100\pi t$. Trong khoảng thời gian từ $0\text{ s}$ đến $0{,}01\text{ s}$, cường độ dòng điện tức thời có giá trị bằng $0{,}5 I_0$ vào những thời điểm:*

- **A.** $\dfrac{1}{500}\text{ s}$ và $\dfrac{2}{500}\text{ s}$.
- **B.** $\dfrac{1}{300}\text{ s}$ và $\dfrac{4}{300}\text{ s}$.
- **C.** $\dfrac{1}{600}\text{ s}$ và $\dfrac{5}{600}\text{ s}$.
- **D.** $\dfrac{1}{400}\text{ s}$ và $\dfrac{3}{400}\text{ s}$.

**Hướng dẫn.** Ta có $0{,}5 I_0 = I_0 \sin 100\pi t \Rightarrow \sin 100\pi t = 0{,}5$, hay

$$100\pi t = \frac{\pi}{2} \pm \frac{\pi}{3} + 2k\pi \implies t = \frac{3}{600} \pm \frac{2}{600} + 0{,}02k \quad (k \in \mathbb{Z}).$$

Với $k = 0$ thu được $t_- = \dfrac{1}{600}\text{ s}$ và $t_+ = \dfrac{5}{600}\text{ s}$. **Chọn C.** $\square$

#### Thí dụ 2

*Đặt vào hai đầu đoạn mạch $R, L, C$ không phân nhánh một hiệu điện thế xoay chiều $u = U_0 \sin \omega t$ thì dòng điện trong mạch là $i = I_0 \sin\!\left(\omega t + \dfrac{\pi}{6}\right)$. Đoạn mạch điện này luôn có:*

- **A.** $Z_L = R$.
- **B.** $Z_L = Z_C$.
- **C.** $Z_L > Z_C$.
- **D.** $Z_L < Z_C$.

**Hướng dẫn.** Theo đề bài $i$ sớm pha hơn $u$ nên mạch có tính dung kháng, suy ra $Z_L < Z_C$. **Chọn D.** $\square$

#### Thí dụ 3

*Đặt hiệu điện thế $u = 125\sqrt{2}\sin 100\pi t\text{ (V)}$ lên hai đầu một đoạn mạch gồm điện trở thuần $R = 30\,\Omega$, cuộn dây thuần cảm có độ tự cảm $L = \dfrac{0{,}4}{\pi}\text{ H}$ và ampe kế mắc nối tiếp (điện trở ampe kế không đáng kể). Số chỉ của ampe kế là:*

- **A.** $2{,}5\text{ A}$.
- **B.** $2{,}0\text{ A}$.
- **C.** $3{,}2\text{ A}$.
- **D.** $1{,}8\text{ A}$.

**Hướng dẫn.** Cảm kháng $Z_L = \omega L = 100\pi \cdot \dfrac{0{,}4}{\pi} = 40\,\Omega$. Tổng trở $Z = \sqrt{R^2 + Z_L^2} = \sqrt{30^2 + 40^2} = 50\,\Omega$. Cường độ hiệu dụng $I = \dfrac{U}{Z} = \dfrac{125}{50} = 2{,}5\text{ A}$. **Chọn A.** $\square$

#### Thí dụ 4

*Đặt vào hai đầu đoạn mạch $R, L, C$ không phân nhánh một hiệu điện thế $u = 220\sqrt{2}\cos\!\left(\omega t - \dfrac{\pi}{2}\right)\text{ (V)}$ thì dòng điện qua mạch có biểu thức $i = 2\sqrt{2}\cos\!\left(\omega t - \dfrac{\pi}{4}\right)\text{ (A)}$. Công suất tiêu thụ của đoạn mạch này là:*

- **A.** $220\text{ W}$.
- **B.** $220\sqrt{2}\text{ W}$.
- **C.** $380\text{ W}$.
- **D.** $380\sqrt{2}\text{ W}$.

**Hướng dẫn.** Độ lệch pha $\varphi = \varphi_u - \varphi_i = -\dfrac{\pi}{2} + \dfrac{\pi}{4} = -\dfrac{\pi}{4}$. Công suất $P = UI\cos\varphi = 220 \cdot 2 \cdot \cos\!\left(-\dfrac{\pi}{4}\right) = 220\sqrt{2}\text{ W}$. **Chọn B.** $\square$

#### Thí dụ 5

*Một máy biến thế lí tưởng có cuộn sơ cấp $1000$ vòng dây mắc vào mạng điện xoay chiều hiệu điện thế hiệu dụng $220\text{ V}$. Khi đó hiệu điện thế hiệu dụng ở hai đầu cuộn thứ cấp là $484\text{ V}$. Số vòng dây của cuộn thứ cấp là:*

- **A.** $1500$.
- **B.** $2000$.
- **C.** $2200$.
- **D.** $2500$.

**Hướng dẫn.** Từ $\dfrac{n_2}{n_1} = \dfrac{U_2}{U_1} \Rightarrow n_2 = \dfrac{484}{220} \cdot 1000 = 2200$. **Chọn C.** $\square$

### Câu hỏi trắc nghiệm tự luyện

**Câu 1.** Đặt vào hai đầu đoạn mạch $R, L, C$ không phân nhánh một hiệu điện thế xoay chiều tần số $50\text{ Hz}$. Biết $R = 25\,\Omega$, cuộn dây thuần cảm $L = \dfrac{1}{\pi}\text{ H}$. Để hiệu điện thế ở hai đầu đoạn mạch trễ pha $\dfrac{\pi}{4}$ so với cường độ dòng điện thì dung kháng của tụ điện là:
A. $175\,\Omega$. &emsp; B. $125\,\Omega$. &emsp; C. $100\,\Omega$. &emsp; D. $150\,\Omega$.

**Câu 2.** Đặt hiệu điện thế $u = U_0 \sin \omega t$ vào hai đầu đoạn mạch $R, L, C$ nối tiếp ($L, C$ không đổi). Điều chỉnh trị số điện trở $R$ để công suất tiêu thụ của đoạn mạch đạt cực đại. Khi đó hệ số công suất của đoạn mạch bằng:
A. $0{,}85$. &emsp; B. $0{,}5$. &emsp; C. $1$. &emsp; D. $\dfrac{\sqrt{2}}{2}$.

**Câu 3.** Một máy biến thế lí tưởng có cuộn sơ cấp $5000$ vòng, thứ cấp $1000$ vòng. Đặt vào hai đầu cuộn sơ cấp hiệu điện thế hiệu dụng $100\text{ V}$ thì hiệu điện thế hiệu dụng ở hai đầu cuộn thứ cấp để hở có giá trị là:
A. $20\text{ V}$. &emsp; B. $40\text{ V}$. &emsp; C. $70\text{ V}$. &emsp; D. $100\text{ V}$.

**Câu 4.** Cho đoạn mạch xoay chiều gồm cuộn dây mắc nối tiếp với tụ điện. Độ lệch pha giữa hiệu điện thế hai đầu cuộn dây và dòng điện là $\dfrac{\pi}{3}$. Hiệu điện thế hiệu dụng giữa hai đầu tụ điện bằng $\sqrt{3}$ lần hiệu điện thế hiệu dụng giữa hai đầu cuộn dây. Độ lệch pha của hiệu điện thế hai đầu cuộn dây so với hiệu điện thế hai đầu đoạn mạch là:
A. $\dfrac{\pi}{2}$. &emsp; B. $\dfrac{\pi}{3}$. &emsp; C. $\dfrac{2\pi}{3}$. &emsp; D. $-\dfrac{\pi}{3}$.

**Câu 5.** Một đoạn mạch $R, L, C$ nối tiếp gồm $R = 100\,\Omega$, cuộn dây thuần cảm $L = \dfrac{1}{\pi}\text{ H}$ và tụ điện có điện dung $C$ thay đổi được. Đặt hiệu điện thế $u = 200\sqrt{2}\sin 100\pi t\text{ (V)}$. Thay đổi $C$ cho đến khi hiệu điện thế giữa hai đầu cuộn dây đạt cực đại. Giá trị cực đại đó bằng:
A. $100\sqrt{2}\text{ V}$. &emsp; B. $200\text{ V}$. &emsp; C. $220\sqrt{2}\text{ V}$. &emsp; D. $220\text{ V}$.

---

**Đáp án kì trước (THTT số 380, tháng 2 năm 2009):** Câu 1: C; Câu 2: C; Câu 3: D; Câu 4: C; Câu 5: D.
