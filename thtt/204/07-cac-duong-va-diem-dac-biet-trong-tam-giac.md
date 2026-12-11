---
layout: thtt_article
title: "Các đường và điểm đặc biệt trong tam giác"
slug: "07-cac-duong-va-diem-dac-biet-trong-tam-giac"
section: "Bạn có biết?"
author: "Lê Quốc Hán"
issue: 204
month: "6"
year: 1994
magazine_pages: "16, 10"
pages: "16, 10"
lang: vi
permalink: /thtt/204/07-cac-duong-va-diem-dac-biet-trong-tam-giac/
---

Các bạn đã biết một số điểm đặc biệt (trực tâm, trọng tâm, tâm đường tròn ngoại tiếp, tâm đường tròn nội tiếp, tâm đường tròn bàng tiếp...) và các đường đặc biệt (đường cao, trung tuyến, phân giác, trung trực...) của một tam giác. Trong bài báo nhỏ này, tôi muốn giúp bạn làm giàu thêm các kết quả đẹp liên quan đến kho tàng ấy.

### 1) Điểm đặc biệt

**a) Điểm Giécgôn (Gergonne):** Giả sử $A_1, B_1, C_1$ là các tiếp điểm của đường tròn nội tiếp tam giác $ABC$ trên các cạnh $BC, CA, AB$. Khi đó $AA_1, BB_1, CC_1$ cắt nhau tại một điểm. Điểm này gọi là *điểm Giécgôn*. Để chứng minh điều đó, ta chỉ cần áp dụng định lí Xêva (Ceva) cho tam giác $ABC$. *(Bản in gốc ghi nhầm là Mênêlauýt.)*

**b) Điểm Brô-oa (Brocard):** Trong tam giác $ABC$, tồn tại hai điểm $M_1$ và $M_2$ thỏa mãn tính chất $\widehat{M_1AB} = \widehat{M_1BC} = \widehat{M_1CA}$ (và tương tự cho $M_2$ theo chiều ngược lại). Điểm này gọi là *điểm Brô-oa*.

Để chứng minh, các bạn có thể dùng phương pháp dựng hình. Nếu biết chút ít về lượng giác, bạn có thể chứng minh dễ dàng: Nếu $\widehat{M_1AB} = \alpha$ thì

$$\operatorname{cotg}\alpha = \operatorname{cotg}A + \operatorname{cotg}B + \operatorname{cotg}C.$$

**c) Điểm Torisenli (Torricelli):** Giả sử $\triangle ABC$ không có góc nào vượt quá $120^\circ$. Khi đó tồn tại duy nhất điểm $T$ trong $\triangle ABC$ thỏa mãn $\widehat{ATB} = \widehat{BTC} = \widehat{CTA} = 120^\circ$. Điểm $T$ có tính chất thú vị: với mọi điểm $M$ trong tam giác $ABC$, ta đều có

$$TA + TB + TC \le MA + MB + MC.$$

(Dấu "$=$" khi và chỉ khi $T \equiv M$.) Điểm $T$ được gọi là *điểm Torisenli*.

---

### 2) Đường đặc biệt

**a) Đường đối trung:** Giả sử $AM$ và $AD$ là đường trung tuyến và phân giác trong của tam giác. Khi đó đường thẳng $AM_1$, đối xứng với $AM$ qua $AD$, gọi là *đường đối trung*. Mỗi tam giác có ba đường đối trung. Bạn hãy nghiên cứu tính chất của chúng.

**b) Đường đẳng giác (và điểm Lemoine):** Giả sử $G$ là trọng tâm $\triangle ABC$. Khi đó tồn tại duy nhất điểm $M$ thỏa mãn tính chất: $AM, BM, CM$ theo thứ tự đối xứng với $AG, BG, CG$ qua phân giác $\hat{A}, \hat{B}, \hat{C}$ tương ứng. Khi đó $AM, BM, CM$ gọi là *đường đẳng giác* (chính là ba đường đối trung đồng quy tại điểm $M$).

Điểm $M$ có tính chất thú vị: với mọi điểm $N \ne M$, $N$ trong tam giác $ABC$, ta có:

$$d^2(M, BC) + d^2(M, CA) + d^2(M, AB) < d^2(N, BC) + d^2(N, CA) + d^2(N, AB).$$

**c) Đường thẳng Ơle (Euler):** Gọi $H, G, O$ là trực tâm, trọng tâm và tâm đường tròn ngoại tiếp tam giác $ABC$. Khi đó $H, G, O$ nằm trên một đường thẳng, đường thẳng này gọi là *đường thẳng Ơle*.

Giả sử $I$ là trung điểm của $HO$. Khi đó ba chân đường cao, ba trung điểm của $3$ cạnh $\triangle ABC$, ba trung điểm của $HA, HB, HC$ đều nằm trên một đường tròn nhận $I$ làm tâm. Đường này gọi là *đường tròn chín điểm Ơle*.

**d) Đường thẳng Simsơn (Simson):** Giả sử $M$ là một điểm tùy ý trên đường tròn ngoại tiếp $\triangle ABC$; $H, I, K$ là chân đường vuông góc hạ từ $M$ xuống các đường thẳng $BC, CA, AB$. Khi đó $H, I, K$ thẳng hàng. Đường thẳng qua $H, I, K$ gọi là *đường thẳng Simsơn*.

---

### Một vài bài toán gợi ý

Đề nghị các bạn chứng minh các kết quả trên và tìm thêm các kết quả mới (thường dùng định lí Xêva hoặc định lí Mênêlauýt để chứng minh). Sau đây là vài gợi ý:

- **Bài toán 1:** Vòng tròn bàng tiếp góc $\hat{A}$ của $\triangle ABC$ tiếp xúc với $BC, CA, AB$ tại $A_1, B_1, C_1$. Khi đó $AA_1, BB_1, CC_1$ cắt nhau tại một điểm.
- **Bài toán 2:** Cho $\triangle ABC$ không cân. $AD$ là phân giác ngoài, $BE$ và $CF$ là các phân giác trong của tam giác ấy. Khi đó $D, E, F$ nằm trên một đường thẳng.
- **Bài toán 3:** Các điểm $D, E, F$ trong tam giác $ABC$ có tính chất: $AD, AE$ chia $\widehat{BAC}$ thành $3$ phần bằng nhau; $BD, BF$ chia $\widehat{ABC}$ thành $3$ phần bằng nhau và $CE, CF$ cũng chia $\widehat{ACB}$ thành $3$ phần bằng nhau. Khi đó tam giác $DEF$ đều.
